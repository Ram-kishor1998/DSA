def find_greater_than_10(number):
    return number > 10

number = [5,10,13,15,3,4,5,6,8]
result = list(filter(find_greater_than_10, number))
print(result)


def name_starts_with_a(names):
    return names.startswith("A")

names = ["Ankit","Anuj","Arun","Pinki","Poonam","Kusum"]
result = list(filter(name_starts_with_a, names))
print(result)
                           