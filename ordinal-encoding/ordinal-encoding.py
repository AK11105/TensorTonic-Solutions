def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    
    ## NAIVE SOLUTION
    # result = [0] * len(values)
    # i = 0
    # j = 0
    # for i in range(len(ordering)):
    #     for j in range(len(values)):
    #         if(values[j]==ordering[i]):
    #             result[j]=i
    #         j+=1
    #     i+=1
    #     j=0
    # return result

    ## OPTIMIZED SOLUTION
    map = {}
    m = len(ordering)
    n = len(values)
    i=0
    for i in range(m):
        map[ordering[i]] = i

    result = [0]*n
    j = 0
    for j in range(n):
        result[j] = map[values[j]]
    return result
            