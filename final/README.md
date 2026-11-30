# Phonebook

A command-line contact manager that stores contacts in JSON and saves after every change.

## Features

- Add, edit, delete, search, and view contacts
- Persists to `phonebook.json` with a versioned wrapper
- Rolls back in-memory changes when a save fails
- Rejects empty inputs, invalid menu choices, and out-of-range indexes
- Clean exit on Ctrl+C

## How to run

```bash
cd ~/python/hello-future/final
python3 phonebook.py
```

## Menu (7 options)
1. Add
2. Edit
3. Save
4. Delete
5. Search
6. View
7. Quit 

## Data format

`phonebook.json` uses a versioned wrapper so the format can change in the future:

```json
{
  "contacts": [
    {"name": "Elone", "phone": "111"}
  ],
  "version": 1
}
```