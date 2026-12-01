import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "phonebook.json")
FIELDS = ["name", "phone"]

def is_valid_row(row, required_fields):
    for field in required_fields:
        if field not in row or row[field] is None:
            return (False, f"missing or bad field: {field}")

    for field in required_fields:
        if not row[field].strip():
            return (False, f"empty field: {field}")
        
    if None in row:
        return(False, "extra columns")
    return (True, None)

def ask_index(message, count):
    while True:
        raw = input(message).strip()
        try:
            i = int(raw)
        except ValueError:
            print("numbers only")
            continue
        idx = i -1
        if 0 <= idx < count:
            return idx
        print(f"choose 1..{count}")

def clean_row(row, fields):
    clean = {}
    for field in fields: 
        value = row.get(field, "")
        if value is None:
            value = ""
        clean[field] = str(value).strip()
    return clean

class Phonebook:
    def __init__(self, filename):
        self.filename = filename
        self.contacts = []
        self.load()

    def load(self):
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
        
        
        except FileNotFoundError:
            self.contacts = []
            return 

        except json.JSONDecodeError:
            self.contacts = []
            return 

        except OSError as e:
            print(f" load failed: {e}")
            self.contacts = []
            return 

        # 1. extract the list from the wrapper (or legacy bare list)
        if isinstance(data, list):
            raw_contacts = data
        elif isinstance(data, dict):
            raw_contacts = data.get("contacts", [])
        else:
            print("load failed: unexpected JSON structure")
            self.contacts = []
            return 
        
        # 2. the extracted value must actually be a list
        if not isinstance(raw_contacts, list):
            print("load failed: contacts is not a list")
            self.contacts = []
            return 
        
        #3. validate + clean every row; skip bad rows
        valid = []
        for row in raw_contacts:
            ok, reason = is_valid_row(row, FIELDS)
            if ok :
                valid.append(clean_row(row, FIELDS))
            else:
                print(f"skipped bad row: {reason}")
        self.contacts = valid

    def save(self):
        payload = {"version": 1, "contacts": self.contacts}
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump(payload, f, indent = 2, ensure_ascii=False, sort_keys=True)
            return True
        
        except OSError as e:
            print(f"save failed: {e}")
            return False

    def is_duplicate(self, name):
        for c in self.contacts:
            if c["name"] == name:
                return True
        return False
    
    def add (self, name, phone):
        
        row ={"name": name, "phone": phone}
        ok, reason = is_valid_row(row, FIELDS)
        if not ok:
            print(f"BAD row: {reason}")
            return False

        if self.is_duplicate(name):
           print(f"{name} already exists")
           return False
        
        self.contacts.append(clean_row(row, FIELDS)) 
        if self.save(): print(f"added {name}."); return True
        else: self.contacts.pop(); print(f"could not save {name}"); return False

    def edit(self, index, new_phone):
        if not(0<= index < len(self.contacts)):
            print("no such contact")
            return False
        
        new_phone = new_phone.strip()
        if not new_phone:
            print("phone required.")
            return False
        
        old_phone = self.contacts[index]["phone"]
        self.contacts[index]['phone'] = new_phone
        
        if self.save():
            print("contact edited.")
            return True
       
        else:
            self.contacts[index]["phone"] = old_phone
            print("could not save change")
            return False

    def delete(self, index):
        if not (0 <= index < len(self.contacts)):
            print("no such contact")
            return False
        removed = self.contacts.pop(index)
        if self.save():
            print(f"deleted {removed['name']}")
            return True
        else:
            self.contacts.insert(index, removed)
            print("could not save deletion")
            return False

    def search (self, keyword):
        result = []
        keyword = keyword.lower()
        for c in self.contacts:
            if keyword in c['name'].lower() or keyword in c['phone']:
                result.append(c)
        return result

    def view(self):
        for i,c in enumerate(self.contacts, 1):
            print(f"{i}. {c['name']}: {c['phone']}")

def main():
    pb = Phonebook(DATA_FILE)

    if pb.contacts:
        print(f"loaded {len(pb.contacts)} contacts.")
    else:
        print("starting fresh.")

    while True:
        print()
        print("1. Add")
        print("2. Edit")
        print("3. Save")
        print("4. Delete")
        print("5. Search")
        print("6. View")
        print("7. Quit")

        raw = input("choice: ").strip()
        try:
            choice = int(raw)
        except ValueError:
            print("only numbers(1-7)!")
            continue

        if choice == 1:
            name = input("name: ")
            phone = input("phone: ")
            if phone in ("", " ") or name in ("", " "):
                print("enter valid info.")
                continue

            pb.add(name, phone)

        elif choice == 2:
            if not pb.contacts:
                print("no contacts")
                continue
            pb.view()
            index = ask_index("index: ", len(pb.contacts)) 
            new_phone = input("new phone: ")
            pb.edit(index, new_phone)

        elif choice == 3:
            pb.save()

        elif choice == 4:
            if not pb.contacts:
                print("no contacts")
                continue
            pb.view()
            index = ask_index("index: ", len(pb.contacts))
            pb.delete(index)

        elif choice == 5:
            keyword = input("search: ").lower()
            result = pb.search(keyword)
            if not result:
                print("no match")
            else:
                for c in result:
                    print(f"{c['name']}: {c['phone']}")

        elif choice == 6:
            pb.view()

        elif choice == 7:
            print("bye!")
            break

        else:
            print("choice must be between (1-7).")
            continue

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nbye!")

