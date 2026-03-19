def fib(a, b):
    fib_sequence = [0, 1]
    for i in range(2, b):
        next_fib = fib_sequence[i - 1] + fib_sequence[i - 2]
        fib_sequence.append(next_fib)
    filter_fib_sequence = [x for x in fib_sequence if a <= x <= b]
    result = ' '.join(map(str, filter_fib_sequence))
    if not result:
        return("В заданном диапазоне нет чисел Фибоначчи")
    else:
        return result
first = int(input('Введите начало диапозона: '))
end = int(input('Введите конец диапозона: '))
for_print = fib(first, end)
print(*for_print)