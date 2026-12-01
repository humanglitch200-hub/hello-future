import json
FIELDS = ['name', 'phone']

def is_valid_row(row, required_fields):
    for field in required_fields:
        if field not in row or not row[field].strip() or not isinstance(field, str):
             return (False, f"missing or bad file: {field}")
    return (True, None) 

def clean_row(row, fields):
        clean = {}
        for field in fields:
            value = row.get("contacts", "")
            if value is None:
                value = ""
            clean[field] = str(value).strip()
        return clean

def safe_load_json(path):
    
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return None

def load_contacts(path):
        data = safe_load_json("mew.json")
        if data is None:
             return []

        contacts = data.get("contacts") if isinstance(data, dict) else None 
        if not isinstance(data["contacts"], list):
            return []

        return [
             clean_row(row, FIELDS)
             for row in contacts
             if is_valid_row(row, FIELDS)
             ]

def write_json_safe(path, obj):
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(obj, f)
        return True
    except OSError as e:
        print(f"Error: {e}")
        return False
    
    

         
    
    

