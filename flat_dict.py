def flatten_dict(data):
    flat_dict = {}

    for key,value in data.items():
        if isinstance(value,dict):
            flat_dict.update(flatten_dict(value))
        else:
            flat_dict[key] = value
    return flat_dict        

data = {
    "name":"ram",
    "city":"delhi",
    "data1":{
        "vill":"jatoli",
        "data2":{
            "h.no":381.,
        }
    }
} 
result = flatten_dict(data)
print(result)
