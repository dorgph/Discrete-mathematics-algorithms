def to_mixed_system(N, bases):
    result = []
    
    for base in reversed(bases):
        result.append(str(N % base))
        N //= base

    result.append(str(N))
    return ' '.join(reversed(result))

# Ввод данных
N = int(input("Введите десятичное число: "))
bases = list(map(int, input("Введите основания разрядов ").split()))

# bases - список оснований для каждой позиции (справа налево)
# N - исходное число
print("Результат ", to_mixed_system(N, bases))
