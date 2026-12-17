#!/usr/bin/python3

def statistics(numbers):
    if not numbers:
        raise ValueError("The list is empty")

    minimum = min(numbers)
    maximum = max(numbers)
    total = sum(numbers)
    average = total / len(numbers)

    sorted_numbers = sorted(numbers)
    middle = len(numbers) // 2

    if len(numbers) % 2 == 0:
        median = (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2
    else:
        median = sorted_numbers[middle]

    return minimum, maximum, total, average, median


try:
#    minimum, maximum, total, average, median = statistics([3, 1, 4, 1, 5, 9, 2])
    minimum, maximum, total, average, median = statistics([])
    print(f"{'Minimum':<12}{minimum:>10.2f}")
    print(f"{'Maximum':<12}{maximum:>10.2f}")
    print(f"{'Sum':<12}{total:>10.2f}")
    print(f"{'Average':<12}{average:>10.2f}")
    print(f"{'Median':<12}{median:>10.2f}")

except ValueError as error:
    print(f"Error: {error}")
