def copy_dict(data):
    copied = data.copy()
    return copied

data = {
    "name":"ram",
    "city":"delhi"
}
new_dict = copy_dict(data)
print("originale_dict:",data)
print("copy_dict:",new_dict)