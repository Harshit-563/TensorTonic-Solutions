def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    res = {}  # initializes an empty dictionary 
    for i, j in zip(ordering, range(len(ordering))):
        res.update({i: j})
    ans = []
    for value in values:
        ans.append(res[value])

    return ans    
        
    
        
    