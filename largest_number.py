def find_largest_numbers(number):
    largest = number[0]

    for num in number:
        if num > largest:
            largest = num

    return largest

number = [12,13,14,15,16]
result = find_largest_numbers(number)
print(result)        
