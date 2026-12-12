def match(taste, movie):
    arr = [i*j for i, j in zip(taste,movie)]
    return sum(arr)
