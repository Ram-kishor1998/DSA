def remove_duplicate(number):
    unique = []

    for num in number:
        if num not in unique:
            unique.append(num)

    return unique

number = [1,2,3,4,5,6,7,8,7,6,5,4,3,3,2,1]
result = remove_duplicate(number)
print(result)        