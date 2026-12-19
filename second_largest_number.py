def find_second_largest(number):
    largest = max(number)
    number.remove(largest)
    second = max(number)
    return second

number = [5,6,7,8,9]
result = find_second_largest(number)
print(result)

def second_largest(number):
    number.sort()

    if len(number) < 2:
        return None

    return number[-2]

number = [1,2,3,5,6]
result = second_largest(number)
print(result)