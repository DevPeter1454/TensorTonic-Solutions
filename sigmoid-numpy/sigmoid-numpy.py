import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    
    # Write code here

    x_array = np.array(x)

    g = 1/ (1 + np.exp(-x_array))

    return g
    pass