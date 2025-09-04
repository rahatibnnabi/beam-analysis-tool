import numpy as np

def singularity_function(x, a, n):
    """
    Implement singularity function identical to MATLAB's sing.m
    
    Parameters:
    x: position where function is evaluated
    a: position of singularity
    n: power of the singularity function
    """
    if isinstance(x, (int, float)):
        if x >= a:
            return (x - a) ** n
        return 0
    else:  # Handle numpy arrays
        result = np.zeros_like(x)
        mask = x >= a
        result[mask] = (x[mask] - a) ** n
        return result