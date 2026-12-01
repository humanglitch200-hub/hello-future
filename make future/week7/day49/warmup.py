import json
FIELDS = ["name", "phone"]

def is_valid_row(row, required_fields):
    for field in required_fields:
        if field not in row or not isinstance(row[field], str) or not row[field].strip():
            return (False, f"bad or missing field: {field}")
    return (True, None)

def clean_row(row, fields):
    clean = {}
    for field in fields:
        value = row.get(field, "")
        if value is None:
            value = ""
        clean[field] = str(value).strip()
    return clean

def write(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f)

write("good.json",{"version": 1, "contacts": [{"name": "Elone", "phone": "111"}]})
write("malformed.json", {"version": 1, "contacts": "oops"})
write("mixed.json", {"version": 1, "contacts": [
    {"name": "Alice", "phone": "111"},
    {"name": "Bob"},                        # missing phone
    {"name": "   ", "phone": "222"},        # empty name
    {"name": "Carol", "phone": 333},        # phone is int, not str
    {"name": "Dave", "phone": "444"},
]})

#Load each with validation:
for fn in ["good.json", "malformed.json", "mixed.json"]:
    with open(fn, "r", encoding="utf-8") as f:
        data = json.load(f)
    raw = data.get("contacts", [])
    if not isinstance(raw, list):
        continue
    valid = []
    for row in raw:
        ok, reason = is_valid_row(row, FIELDS)
        if ok:
            valid.append(clean_row(row, FIELDS))
        else:
            print(f"{fn}: Skippeed bad row ({reason}): {row}")
    print(f"{fn}: loaded {len(valid)} contacts -> {valid}")