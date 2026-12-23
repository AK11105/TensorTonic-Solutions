import numpy as np

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    # Write code here
    result = []
    for i in range(seq_len):
        temp = []
        for j in range(d_model):
            pow = 2*(j//2) / d_model
            value = base**pow
            if(j%2==0):
                temp.append(np.sin(i/value))
            else:
                temp.append(np.cos(i/value))
        result.append(temp)

    return np.asarray(result)
        