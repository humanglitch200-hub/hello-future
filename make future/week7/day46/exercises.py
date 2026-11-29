import os, json
def safe_append(lst, item):
    add = lst.append(item)
    if len(lst) > 100:
        print("save failure.")
        lst.pop(item)
        return False
    return True

def safe_update(dct, key, new_value):
    old = dct.get(key)
    dct[key] = new_value
    if key == "forbidden":   
        if old is None:
            del dct[key]
        else:
            dct[key] = old
        return False
    return True

def safe_delete(lst, index):
    remove = lst.pop(index)
    if remove == "keepme":
        lst.insert(index, remove)
        return False
    return True

