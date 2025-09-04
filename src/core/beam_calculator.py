import numpy as np
from .singularity_functions import singularity_function
import matplotlib.pyplot as plt

class BeamCalculator:
    def __init__(self, L, supports, point_loads=None, distributed_loads=None, moments=None):
        """
        Initialize beam calculator with beam properties.
        
        Parameters:
        L : float
            Length of the beam
        supports : list
            List containing positions of supports [left_support, right_support]
        point_loads : list of tuples
            List of (magnitude, position) for point loads
        distributed_loads : list of tuples
            List of (start_magnitude, end_magnitude, start_position, end_position) for distributed loads
        moments : list of tuples
            List of (magnitude, position) for moments
        """
        self.L = L
        self.A = supports[0]
        self.B = supports[1]
        
        # Initialize with empty lists if None
        self.point_loads = point_loads if point_loads else []
        self.distributed_loads = distributed_loads if distributed_loads else []
        self.moments = moments if moments else []
        
        # Calculate reactions
        self.Ra, self.Rb = self._calculate_reactions()

    def _calculate_reactions(self):
        """Calculate support reactions using equilibrium equations."""
        # Moment equilibrium about point A
        moment = 0
        total_load = 0
        
        # Contribution from point loads
        for P, pos in self.point_loads:
            moment += P * (pos - self.A)
            total_load += P
        
        # Contribution from distributed loads
        for q_start, q_end, a, b in self.distributed_loads:
            length = b - a
            area = 0.5 * (q_start + q_end) * length  # Area of trapezoid
            
            if abs(q_start + q_end) > 1e-10:  # Avoid division by zero
                # MATLAB's centroid calculation formula
                center = a + length * (2 * q_end + q_start) / (3 * (q_start + q_end))
            else:
                # If area is zero, centroid doesn't matter
                center = (a + b) / 2
            
            moment += area * (center - self.A)
            total_load += area
        
        # Contribution from moments (direct addition as in MATLAB)
        for M, _ in self.moments:
            moment += M
        
        # Calculate reactions exactly as in MATLAB
        Rb = -moment / (self.B - self.A)
        Ra = -(total_load + Rb)
        
        return Ra, Rb

    def shear_force(self, x):
        """Calculate shear force at position x."""
        if isinstance(x, (int, float)):
            x = np.array([x])
        
        # Initialize shear force
        V = np.zeros_like(x)
        
        # Add contribution from point loads (negated as in MATLAB)
        for P, pos in self.point_loads:
            V = V + (-P) * singularity_function(x, pos, 0)
        
        # Add contribution from reactions (also negated as in MATLAB)
        V = V + (-self.Ra) * singularity_function(x, self.A, 0) + (-self.Rb) * singularity_function(x, self.B, 0)
        
        # Add contribution from distributed loads (exactly as in MATLAB)
        for q_start, q_end, a, b in self.distributed_loads:
            m = (q_end - q_start) / (b - a)
            V = V + (-q_start) * singularity_function(x, a, 1) + q_end * singularity_function(x, b, 1) \
                + (-m/2) * singularity_function(x, a, 2) + (m/2) * singularity_function(x, b, 2)
        
        return V

    def bending_moment(self, x):
        """Calculate bending moment at position x using MATLAB's exact formulation."""
        if isinstance(x, (int, float)):
            x = np.array([x])
        
        # Initialize bending moment
        M = np.zeros_like(x)
        
        # Add contribution from point loads
        for P, pos in self.point_loads:
            M = M + (-P) * singularity_function(x, pos, 1)
        
        # Add contribution from reactions
        M = M + (-self.Ra) * singularity_function(x, self.A, 1) + (-self.Rb) * singularity_function(x, self.B, 1)
        
        # Add contribution from distributed loads
        # CRITICAL FIX: Using the exact formula from MATLAB
        for q_start, q_end, a, b in self.distributed_loads:
            m = (q_end - q_start) / (b - a)
            
            # MATLAB uses this formula with 1/2 instead of 1/1
            M = M + (-q_start/2) * singularity_function(x, a, 2) + (q_end/2) * singularity_function(x, b, 2) \
                + (-m/6) * singularity_function(x, a, 3) + (m/6) * singularity_function(x, b, 3)
        
        # Add contribution from moments
        for M_val, pos in self.moments:
            M = M + M_val * singularity_function(x, pos, 0)
        
        return M

    def calculate_diagrams(self, num_points=1000):
        """Calculate shear force and bending moment diagrams."""
        x = np.linspace(0, self.L, num_points)
        V = self.shear_force(x)
        M = self.bending_moment(x)
        
        return x, V, M

    def plot_beam_analysis(self):
        """Plot beam diagram, shear force, and bending moment."""
        # Calculate analysis points
        x = np.linspace(0, self.L, 1000)
        V = self.shear_force(x)
        M = self.bending_moment(x)
        
        # Create figure
        fig, axes = plt.subplots(3, 1, figsize=(12, 10))
        
        # Plot beam diagram
        ax_beam = axes[0]
        ax_beam.set_title(f"Beam Diagram - Support Reactions: A={self.Ra:.2f} lb, B={self.Rb:.2f} lb")
        ax_beam.plot([0, self.L], [0, 0], 'b-', linewidth=2)
        ax_beam.set_xlim(0, self.L)
        ax_beam.set_ylim(-1, 1)
        
        # Plot supports
        ax_beam.plot([self.A, self.A], [-0.1, 0], 'k-', linewidth=2)
        ax_beam.plot([self.B, self.B], [-0.1, 0], 'k-', linewidth=2)
        ax_beam.text(self.A, -0.4, "←", fontsize=16)
        ax_beam.text(self.B, -0.4, "←", fontsize=16)
        
        # Plot point loads
        for P, pos in self.point_loads:
            ax_beam.arrow(pos, 0.5, 0, -0.4, head_width=0.2, head_length=0.1, fc='r', ec='r')
            ax_beam.text(pos, 0.7, f"{P:.1f} lb", ha='center')
        
        # Plot distributed loads with corrected visualization
        for q_start, q_end, a, b in self.distributed_loads:
            # Create triangle or trapezoid shape based on load
            x_load = np.linspace(a, b, 10)
            if q_start == q_end:  # Uniform load
                y_top = np.full_like(x_load, 0.5)
            else:  # Triangular or trapezoidal
                slope = (q_end - q_start) / (b - a)
                y_top = 0.5 * np.ones_like(x_load) + 0.2 * ((x_load - a) * slope / q_start)
            
            # Draw the distributed load
            ax_beam.fill_between(x_load, 0.5, y_top, color='orange', alpha=0.7)
            ax_beam.text((a+b)/2, 0.7, f"{(q_start+q_end)/2:.1f} lb/ft", ha='center')
        
        # Plot moments
        for M, pos in self.moments:
            circle = plt.Circle((pos, 0), 0.2, fill=False, color='g')
            ax_beam.add_patch(circle)
            # Draw arrow to show direction (clockwise is positive)
            if M > 0:  # Clockwise
                ax_beam.arrow(pos, 0, 0.1, 0.1, head_width=0.05, head_length=0.05, fc='g', ec='g')
            else:  # Counter-clockwise
                ax_beam.arrow(pos, 0, -0.1, 0.1, head_width=0.05, head_length=0.05, fc='g', ec='g')
            ax_beam.text(pos, 0.3, f"{M:.1f} lb-ft", ha='center')
        
        # Plot shear force diagram
        ax_shear = axes[1]
        ax_shear.plot(x, V, 'b-', linewidth=2)
        ax_shear.set_title("Shear Force Diagram")
        ax_shear.set_xlabel("Position (ft)")
        ax_shear.set_ylabel("Shear Force (lb)")
        ax_shear.grid(True)
        
        # Plot bending moment diagram
        ax_moment = axes[2]
        ax_moment.plot(x, M, 'b-', linewidth=2)
        ax_moment.set_title("Bending Moment Diagram")
        ax_moment.set_xlabel("Position (ft)")
        ax_moment.set_ylabel("Bending Moment (lb-ft)")
        ax_moment.grid(True)
        
        plt.tight_layout()
        return fig

    def parse_moment_input(self, moment_str):
        """Parse moment input string into a list of (magnitude, position) tuples."""
        if not moment_str or moment_str.strip() == '':
            return []
        
        moments = []
        for item in moment_str.strip().split():
            try:
                M, pos = map(float, item.split())
                moments.append((M, pos))  # Note: Clockwise moment is positive
            except ValueError:
                raise ValueError(f"Invalid moment format: {item}. Expected 'magnitude position'")
        
        return moments