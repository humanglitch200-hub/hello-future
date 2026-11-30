def safe_get(lst, index):
    if 0 <= index < len(lst):
        return lst[index]
    else:
        return None

def ask_index(message, count):
    while True:
        raw =input(message).strip()
        try:
            i = int(raw)
        except ValueError:
            print("numbers only")
            continue
        idx = i - 1
        if 0 <= idx < count:
            return idx
        print(f"choose 1..{count}")

def safe_pop(lst, index):
    if 0 <= index < len(lst):
        return lst.pop(index)
    print("no such item")
    return None

print(safe_get(["a", "b", "c"], 10))
print(safe_get(["a", "b", "c"], 1))
print(ask_index("enter: ", 10))
print(ask_index("enter: ", 10))
print(safe_pop(["s", "u", "o"], 2))
print(safe_pop(["s", "u", "o"], 22))
    

    