def divide_in_base(number, base_from, base_to):
    quotient = []
    remainder = 0

    for digit in number:
        current = remainder * base_from + int(digit)
        q_digit = current // base_to
        remainder = current % base_to
        quotient.append(str(q_digit))

    quotient_str = ''.join(quotient).lstrip('0')
    if quotient_str == '':
        quotient_str = '0'

    return quotient_str, remainder


def convert(N, base_from, base_to):
    if N == "0":
        return "0"

    result = ""

    while N != "0":
        N, remainder = divide_in_base(N, base_from, base_to)
        result = str(remainder) + result

    return result


# Ввод данных
N = input("Введите число: ")
x = int(input("Введите основание исходной системы (2-10): "))
y = int(input("Введите основание целевой системы (2-10): "))

print("Результат:",convert(N, x, y))
