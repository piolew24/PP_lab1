def Add(numbers):
    if len(numbers) == 0:
        return 0
    numbers = numbers.replace("\n", ",")
    if (numbers[-1] == ","):
        raise ValueError
    numbers = numbers.split(",")
    sum = 0
    for number in numbers:
        sum += int(number)
    return sum
