import sys
import os
import numpy as np
from PyQt6.QtGui import QFont, QIcon, QPixmap
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QMessageBox, QFormLayout, QGroupBox, QSizePolicy
)
from matplotlib.figure import Figure
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas

from core.beam_calculator import BeamCalculator

class BeamAnalysisApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Set window icon explicitly
        icon_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "resources", "icon", "beam.ico")
        self.setWindowIcon(QIcon(icon_path))
        
        self.setWindowTitle("SFD, BMD Generator for Simply Supported Beam")
        self.setMinimumSize(600, 600)
        central_widget = QWidget()
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(18)
        # Title
        title = QLabel("Beam Analysis Tool")
        title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title)
        # Helper for group title
        def group_title(text):
            lbl = QLabel(text)
            lbl.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
            return lbl
        # Units Group
        units_group = QGroupBox()
        units_layout = QVBoxLayout()
        units_layout.setContentsMargins(12, 12, 12, 12)
        units_layout.setSpacing(8)
        units_layout.addWidget(group_title("Define Units"))
        form = QFormLayout()
        self.length_unit_input = QLineEdit("m")
        # self.length_unit_input.setToolTip("Unit for beam length (e.g., m, ft)")
        self.force_unit_input = QLineEdit("kN")
        # self.force_unit_input.setToolTip("Unit for force (e.g., kN, N, lb)")
        form.addRow(self._label_with_tooltip("Length Unit:", "Unit for beam length (e.g., m, ft)"), self.length_unit_input)
        form.addRow(self._label_with_tooltip("Force Unit:", "Unit for force (e.g., kN, N, lb)"), self.force_unit_input)
        units_layout.addLayout(form)
        units_group.setLayout(units_layout)
        main_layout.addWidget(units_group)
        # Beam Geometry Group
        geom_group = QGroupBox()
        geom_layout = QVBoxLayout()
        geom_layout.setContentsMargins(12, 12, 12, 12)
        geom_layout.setSpacing(8)
        geom_layout.addWidget(group_title("Beam Geometry"))
        form = QFormLayout()
        self.beam_length_input = QLineEdit()
        # self.beam_length_input.setToolTip("Total length of the beam (e.g., 12)")
        self.support_positions_input = QLineEdit()
        # self.support_positions_input.setToolTip("Positions of supports (e.g., 0 12)")
        form.addRow(self._label_with_tooltip("Beam Length:", "Total length of the beam (e.g., 12)"), self.beam_length_input)
        form.addRow(
            self._label_with_tooltip(
            "Support Positions:",
            "Enter support positions as two values separated by spaces, representing the locations of the left and right supports measured from the left face of the beam.\nExample: 0 12\nBoth values must be within the beam length."
            ),
            self.support_positions_input
        )
        geom_layout.addLayout(form)
        geom_group.setLayout(geom_layout)
        main_layout.addWidget(geom_group)
        # Force Input Group
        force_group = QGroupBox()
        force_layout = QVBoxLayout()
        force_layout.setContentsMargins(12, 12, 12, 12)
        force_layout.setSpacing(8)
        force_layout.addWidget(group_title("Force Input"))
        form = QFormLayout()
        self.point_loads_input = QLineEdit()
        # self.point_loads_input.setToolTip("Vertical point loads as pairs: magnitude position (e.g., 20 9)")
        self.distributed_loads_input = QLineEdit()
        # self.distributed_loads_input.setToolTip("Distributed loads: start_mag end_mag start_pos end_pos (e.g., 10 10 0 6)")
        self.moments_input = QLineEdit()
        # self.moments_input.setToolTip("Moments as pairs: magnitude position (e.g., 10 4)")
        form.addRow(
            self._label_with_tooltip(
            "Vertical Point Loads:",
            "Enter vertical point loads as pairs of magnitude and position, separated by spaces.\nEach pair represents one load: magnitude followed by its position from the left face of the beam.\nFor multiple loads, enter additional pairs separated by spaces.\nExample: 20 9 15 5."
            ),
            self.point_loads_input
        )
        form.addRow(
            self._label_with_tooltip(
            "Vertical Distributed Loads:",
            "Enter distributed loads as sets of four values: start magnitude, end magnitude, start position, and end position, all separated by spaces.\nPositions are measured from the left face of the beam.\nEach set defines one distributed load segment along the beam.\nFor multiple distributed loads, enter additional sets separated by spaces.\nExample: 10 10 0 6 5 8 6 12."
            ),
            self.distributed_loads_input
        )
        form.addRow(
            self._label_with_tooltip(
            "Moments:",
            "Enter moments as pairs of magnitude and position, separated by spaces.\nEach pair represents one moment: magnitude followed by its position from the left face of the beam.\nFor multiple moments, enter additional pairs separated by spaces.\nExample: 10 4 -5 8."
            ),
            self.moments_input
        )
        force_layout.addLayout(form)
        force_group.setLayout(force_layout)
        main_layout.addWidget(force_group)
        # Buttons
        button_layout = QHBoxLayout()
        self.calculate_button = QPushButton(" Run")
        self.calculate_button.setIcon(QIcon.fromTheme("media-playback-start"))
        self.calculate_button.setFont(QFont("Segoe UI", 12))
        self.calculate_button.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; border-radius: 8px; padding: 8px 24px; } QPushButton:hover { background-color: #45a049; }")
        self.calculate_button.clicked.connect(self.calculate)
        button_layout.addWidget(self.calculate_button)
        self.help_button = QPushButton(" Help(?)")
        self.help_button.setFont(QFont("Segoe UI", 12))
        self.help_button.setStyleSheet("QPushButton { background-color: #2196F3; color: white; border-radius: 8px; padding: 8px 24px; } QPushButton:hover { background-color: #1976D2; }")
        self.help_button.clicked.connect(self.show_help)
        button_layout.addWidget(self.help_button)
        main_layout.addLayout(button_layout)
        main_layout.addStretch(1)
        self.setCentralWidget(central_widget)

    def _label_with_tooltip(self, text, tooltip):
        label = QLabel(text)
        label.setFont(QFont("Segoe UI", 11))
        icon = QLabel()
        icon.setPixmap(QPixmap(16, 16))
        icon.setScaledContents(True)
        icon.setToolTip(tooltip)
        # Use a unicode info icon or a pixmap
        icon.setText("\u2139")
        icon.setFont(QFont("Segoe UI", 13))
        icon.setStyleSheet("QLabel { color: #2196F3; margin-left: 4px; }")
        container = QWidget()
        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(2)
        layout.addWidget(label)
        layout.addWidget(icon)
        layout.addStretch(1)
        return container

    def parse_point_loads(self, text):
        if not text.strip():
            return []
        vals = list(map(float, text.strip().split()))
        return [(vals[i], vals[i+1]) for i in range(0, len(vals), 2)]

    def parse_distributed_loads(self, text):
        if not text.strip():
            return []
        vals = list(map(float, text.strip().split()))
        return [(vals[i], vals[i+1], vals[i+2], vals[i+3]) for i in range(0, len(vals), 4)]

    def parse_moments(self, text):
        if not text.strip():
            return []
        vals = list(map(float, text.strip().split()))
        return [(vals[i], vals[i+1]) for i in range(0, len(vals), 2)]

    def calculate(self):
        try:
            L = float(self.beam_length_input.text())
            supports = list(map(float, self.support_positions_input.text().strip().split()))
            point_loads = self.parse_point_loads(self.point_loads_input.text())
            distributed_loads = self.parse_distributed_loads(self.distributed_loads_input.text())
            moments = self.parse_moments(self.moments_input.text())
            calculator = BeamCalculator(
                L, supports,
                point_loads=point_loads,
                distributed_loads=distributed_loads,
                moments=moments
            )
            x, V, M = calculator.calculate_diagrams()
            max_shear = np.max(np.abs(V))
            max_shear_pos = x[np.argmax(np.abs(V))]
            max_bend = np.max(np.abs(M))
            max_bend_pos = x[np.argmax(np.abs(M))]
            # Results window
            self.results_window = ResultsWindow(
                calculator.Ra, calculator.Rb,
                self.force_unit_input.text(),
                max_shear, max_shear_pos,
                max_bend, max_bend_pos,
                self.length_unit_input.text(),
                supports
            )
            self.results_window.show()
            # SFD window
            self.sfd_window = DiagramWindow(
                x, V,
                "Shear Force Diagram",
                "Shear Force",
                f"Position ({self.length_unit_input.text()})",
                "blue",
                self.force_unit_input.text()
            )
            self.sfd_window.show()
            # BMD window
            self.bmd_window = DiagramWindow(
                x, M,
                "Bending Moment Diagram",
                "Bending Moment",
                f"Position ({self.length_unit_input.text()})",
                "red",
                f"{self.force_unit_input.text()}-{self.length_unit_input.text()}"
            )
            self.bmd_window.show()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def show_help(self):
        help_text = """
        <h3>Beam Analysis Tool Help</h3>
        <p><b>Author:</b> Rahat Ibn Nabi (<a href="https://github.com/rahatibnnabi">GitHub</a>)</p>
        <p><b>Project Homepage:</b> <a href="https://github.com/rahatibnnabi/beam-analysis-tool.git">GitHub Repository</a></p>
        <p><b>Demo:</b> <a href="https://youtu.be/LoqDQa-o-UA">YouTube Video</a></p>
        <hr>
        <p><b>Input Format:</b></p>
        <ul>
            <li><b>Beam Length:</b> Single value (e.g., 10)</li>
            <li><b>Support Positions:</b> Two values for left and right supports (e.g., 0 8)</li>
            <li><b>Point Loads:</b> Pairs of magnitude and position (e.g., 5 3 -2 7)</li>
            <li><b>Distributed Loads:</b> Sets of start magnitude, end magnitude, start position, end position (e.g., 2 2 3 5 -3 -1 6 8)</li>
            <li><b>Moments:</b> Pairs of magnitude and position (e.g., 10 4)</li>
        </ul>
        <p><b>Note:</b></p>
        <ul>
            <li>All positions are measured from the left face of the beam.</li>
            <li>Every value or pair/set of loads should be separated by a space.</li>
        </ul>
        <p><b>Sign Convention:</b></p>
        <ul>
            <li>Downward forces are positive</li>
            <li>Upward forces are negative</li>
            <li>Clockwise moments are positive</li>
            <li>Counter-clockwise moments are negative</li>
        </ul>
        """
        QMessageBox.information(self, "Help", help_text)

class ResultsWindow(QWidget):
    def __init__(self, Ra, Rb, force_unit, max_shear, max_shear_pos, max_bend, max_bend_pos, length_unit, supports):
        super().__init__()
        self.setWindowTitle("Results")
        layout = QVBoxLayout()
        layout.addWidget(QLabel(f"Support Reaction at {supports[0]:.2f} {length_unit}: {Ra:.2f} {force_unit}"))
        layout.addWidget(QLabel(f"Support Reaction at {supports[1]:.2f} {length_unit}: {Rb:.2f} {force_unit}"))
        layout.addWidget(QLabel(f"Max Shear Force: {max_shear:.2f} {force_unit} at {max_shear_pos:.2f} {length_unit}"))
        layout.addWidget(QLabel(f"Max Bending Moment: {max_bend:.2f} {force_unit}-{length_unit} at {max_bend_pos:.2f} {length_unit}"))
        self.setLayout(layout)

class DiagramWindow(QWidget):
    def __init__(self, x, y, title, ylabel, xlabel, fill_color, unit):
        super().__init__()
        self.setWindowTitle(title)
        layout = QVBoxLayout()
        fig = Figure(figsize=(7, 4), tight_layout=True)
        canvas = FigureCanvas(fig)
        ax = fig.add_subplot(111)
        # Enclose the plot border
        x_enclosed = [x[0]] + list(x) + [x[-1]]
        y_enclosed = [0] + list(y) + [0]
        ax.fill_between(x_enclosed, y_enclosed, 0, color=fill_color, alpha=0.5)
        ax.plot(x, y, color=fill_color, linewidth=2)
        # Draw vertical border at start
        ax.plot([x[0], x[0]], [0, y[0]], color=fill_color, linewidth=2)
        # Draw vertical border at end
        ax.plot([x[-1], x[-1]], [y[-1], 0], color=fill_color, linewidth=2)
        ax.set_title(title)
        ax.set_ylabel(f"{ylabel} ({unit})")
        ax.set_xlabel(xlabel)
        ax.grid(True)
        # Add matplotlib navigation toolbar for zoom, pan, save
        from matplotlib.backends.backend_qt5 import NavigationToolbar2QT
        toolbar = NavigationToolbar2QT(canvas, self)
        layout.addWidget(toolbar)
        layout.addWidget(canvas)
        self.setLayout(layout)
        # Add mouse hover event for tooltip
        def on_motion(event):
            if event.inaxes == ax and event.xdata is not None and event.ydata is not None:
                x_val = event.xdata
                y_val = event.ydata
                self.setToolTip(f"Position: {x_val:.2f}, Value: {y_val:.2f}")
            else:
                self.setToolTip("")
        canvas.mpl_connect('motion_notify_event', on_motion)