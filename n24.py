def partial_sums(*args):
    result = [0]
    current = 0
    for x in args:
        current += x
        result.append(current)
    return result