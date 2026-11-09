
def bubble_sort(numbers):
    number = numbers.copy()

    for i in range(len(number)):
        for j in range(len(number) - i - 1):

            if number[j] > number[j + 1]:
                number[j], number[j + 1] = number[j + 1], number[j]

    return number


def bubble_sort(numbers):
    number = numbers.copy()

    for i in range(len(number)):
        for j in range(len(number) - i - 1):

            if number[j] > number[j + 1]:
                number[j], number[j + 1] = number[j + 1], number[j]

    return number