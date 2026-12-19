def first_non_repeating_char(s):

    for char in s:
        if s.count(char) == 1:
            return char

s = "swiss"
result = first_non_repeating_char(s)
print(result)        


def non_repeating_char(s):
    non_repeating = []

    for char in s:
        if s.count(char) == 1:
            non_repeating.append(char)

    return non_repeating
s = "swiss"
result = non_repeating_char(s)
print(result)        