# 
def nikou(a, b):
    results = set()
    if a != 0 and b != 0:
        results.add((a + b, f"{a} + {b}"))
        results.add((a - b, f"{a} - {b}"))
        results.add((b - a, f"{b} - {a}"))
        results.add((a * b, f"{a} * {b}"))
        results.add((a / b, f"{a} / {b}"))
        results.add((b / a, f"{b} / {a}"))
    elif a == 0:
        results.add((b, f"{b}"))
        results.add((-b, f"-{b}"))
        results.add((0, "0"))
    else:
        results.add((a, f"{a}"))
        results.add((-a, f"-{a}"))
        results.add((0, "0"))
    return results

def sankou(a, b, c):
    resultSet = set()
    for val1, expr1 in nikou(a, b):
        for val2, expr2 in nikou(val1, c):
            resultSet.add((val2, f"({expr1}) → ({expr2})"))
    for val1, expr1 in nikou(b, c):
        for val2, expr2 in nikou(val1, a):
            resultSet.add((val2, f"({expr1}) → ({expr2})"))
    for val1, expr1 in nikou(c, a):
        for val2, expr2 in nikou(val1, b):
            resultSet.add((val2, f"({expr1}) → ({expr2})"))
    return resultSet

def yonkou(a, b, c, d):
    resultSet = set()
    for val1, expr1 in nikou(a, b):
        for val2, expr2 in sankou(val1, c, d):
            resultSet.add((val2, f"({expr1}) → {expr2}"))
    for val1, expr1 in nikou(a, c):
        for val2, expr2 in sankou(val1, b, d):
            resultSet.add((val2, f"({expr1}) → {expr2}"))
    for val1, expr1 in nikou(a, d):
        for val2, expr2 in sankou(val1, b, c):
            resultSet.add((val2, f"({expr1}) → {expr2}"))
    for val1, expr1 in nikou(b, c):
        for val2, expr2 in sankou(val1, a, d):
            resultSet.add((val2, f"({expr1}) → {expr2}"))
    for val1, expr1 in nikou(b, d):
        for val2, expr2 in sankou(val1, a, c):
            resultSet.add((val2, f"({expr1}) → {expr2}"))
    for val1, expr1 in nikou(c, d):
        for val2, expr2 in sankou(val1, a, b):
            resultSet.add((val2, f"({expr1}) → {expr2}"))
    return resultSet
