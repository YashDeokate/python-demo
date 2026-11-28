

def bonus(salary):
    if salary >= 80000:
        return salary * 0.20
    elif salary >= 50000:
        return salary * 0.10
    else:
        return salary * 0.05