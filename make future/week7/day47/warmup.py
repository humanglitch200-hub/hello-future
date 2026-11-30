#EXERCISE 1
xs = ["a", "b", "c"]

# 1. Negative index wrap
print("xs[-1]:", xs[-1])
print("xs[-2]:", xs[-2])

# 2. Out-of-range crash - trace it
try:
    print(xs[10])
except IndexError as e:
    print(f"Error: {e}")


# EXERCISE 2
def safe_get(xs, i):
    if 0 <= i < len(xs):
        return xs[i]
    else:
        return None

print(safe_get(["a", "b", "c"], -1))