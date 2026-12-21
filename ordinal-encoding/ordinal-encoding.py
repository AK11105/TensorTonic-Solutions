def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    result = [0] * len(values)
    i = 0
    j = 0
    for i in range(len(ordering)):
        for j in range(len(values)):
            if(values[j]==ordering[i]):
                result[j]=i
            j+=1
        i+=1
        j=0
    return result
            