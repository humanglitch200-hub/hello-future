def try_write(path, text):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return True
    except OSError as e:
        print(f"write failed: {e}")
        return False

#Success case
print("ok path:", try_write("/tmp/test45.txt", "hello"))

#Failure case
print("bad path:", try_write("/nope/folder/x.txt", "hello"))

def validate_str(value, field_name):
    value = value.strip()
    if not value:
        return (False, f"{field_name} required.")
    return (True, None)

print(validate_str("   Alice ", "name"))
print(validate_str("","phone"))

