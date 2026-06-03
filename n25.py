def solve(*coefficients):
    if len(coefficients) == 0 or len(coefficients) > 3:
        return None
    
    if len(coefficients) == 1:
        c = coefficients[0]
        if c == 0:
            return ["all"]
        return []
    
    if len(coefficients) == 2:
        b, c = coefficients
        if b == 0:
            if c == 0:
                return ["all"]
            return []
        return [-c / b]
    
    a, b, c = coefficients
    if a == 0:
        if b == 0:
            if c == 0:
                return ["all"]
            return []
        return [-c / b]
    
    D = b**2 - 4*a*c
    if D < 0:
        return []
    if D == 0:
        return [-b / (2*a)]
    sqrtD = D**0.5
    return [(-b - sqrtD) / (2*a), (-b + sqrtD) / (2*a)]