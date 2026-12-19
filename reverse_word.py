def reverse_list(number):
    reversed = []

    reversed = int(str(number)[::-1])

    return reversed

print(reverse_list(123456))



def reverse_list(number):
    reversed_list = []

    for num in number:
        reversed_list.insert(0,num)

    return reversed_list

number = [1,2,3,4,5,6]
result = reverse_list(number)
print(result) 


def reverse_string(text):
    if isinstance(text,str):
        text1 = ""
        words = text.split()

        for word in words:
            text1 += "".join(word[::-1]) + " "
        return text1.strip()
    else:
        print("please pass string only")
text = "python is coding language"
result = reverse_string(text)
print(result)            