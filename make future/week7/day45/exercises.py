def save_or_report(data, path):
    try:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(data)
    
    except OSError as e:
        print(f"save failed: {e}")
        return False

    print(f"saved to: {path}")
    return True

def add_item(items, item):
    stripped = item.strip().lower()
    if not stripped:
        print("empty item.")
        return False
    
    if stripped in (x.lower() for x in items):
        print(f"Duplicate : {item}")
        return False

    items.append(stripped)
    return True

def update_file(path, new_line):
    try:
        with open(path, 'r')as f:
            lines = f.readlines()
    
    except FileNotFoundError:
        lines = []
        
    except OSError as e:
        print(f"save failed: {e}")
        return False
    
    lines.append(new_line + "\n")
    with open (path, "w") as f:
        f.writelines(lines)
    return True

    