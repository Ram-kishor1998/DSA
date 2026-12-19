def flatten_lists(number):
    flatten_list = []

    for num in number:
        if isinstance(num,list):
            flatten_list.extend(flatten_lists(num))
        else:
            flatten_list.append(num)

    return flatten_list        

number = [1,2,3,4,[5,6,[7,8,[9]]]]
result = flatten_lists(number)
print(result) 


def flatten_list_with_depth(number,depth):
    flatten_lists = []

    for num in number:
        if isinstance(num, list) & depth > 0:
            flatten_lists.extend(flatten_list_with_depth(num, depth - 1))
        else:
            flatten_lists.append(num)
    return flatten_lists 

number = [1,2,3,4,[5,6,[7,8,[9]]]]
result = flatten_list_with_depth(number,3)
print(result)     
                         