items = ["a", "b", "c"]

def try_add(item, should_fail):
    items.append(item)
    if should_fail:
        items.pop()
        print(f"could not add {item}; items= {items}")
        return False
    print(f"added {item}; items={items}")
    return True

try_add("d", False)
try_add("f", True)

ys = ["a", "b", "c", "d"]
del ys[2]
print("after del:", ys)

xs = ["a", "b", "c", "d"]
removed = xs.pop(2)
print("removed: ", removed)
print("after pop:", xs)