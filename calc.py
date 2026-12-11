def plus(a,b):
    """Складывает два числа."""
    if type(a) not in (int,float) or type(b) not in (int, float):
        raise ValueError("Введено неверно")
    return a+b

def minus(a, b):
    """Вычитает второе число из первого."""
    if type(a) not in (int, float) or type(b) not in (int,float):
        raise ValueError("Введено неверно")
    return a-b

def mul(a,b):
    """Умножает два числа."""
    if type(a) not in (int,float) or type(b) not in (int,float):
        raise ValueError("Введено неверно")
    return a * b
