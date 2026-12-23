import numpy as np

def positional_encoding(seq_len: int, d_model: int, base: float = 10000.0) -> np.ndarray:
    """
    Returns a NumPy array of shape (seq_len, d_model).
    """
    # Write code here
    # result = []
    # for i in range(seq_len):
    #     temp = []
    #     for j in range(d_model):
    #         pow = 2*(j//2) / d_model
    #         value = base**pow
    #         if(j%2==0):
    #             temp.append(np.sin(i/value))
    #         else:
    #             temp.append(np.cos(i/value))
    #     result.append(temp)

    # return np.asarray(result)

    # Optimized
    pos = np.arange(seq_len).reshape(seq_len,1) #pos = np.arange(seq_len)[:, np.newaxis] Fancier version of same
    dim = np.arange(d_model).reshape(1, d_model)

    angles = pos / (base ** (2 * (dim // 2) / d_model))

    pe = np.zeros((seq_len, d_model))
    pe[:, 0::2] = np.sin(angles[:, 0::2]) #array[row_slice, column_slice]
    pe[:, 1::2] = np.cos(angles[:, 1::2]) #array[start_index::jump]

    return pe
    
        