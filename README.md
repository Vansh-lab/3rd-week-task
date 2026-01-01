# Contact Management System - Week 3 Internship Project

##  Project Description

This Contact Management System is a beginner-friendly, menu-driven Python program that allows you to add, search, update, delete, and display contacts. Contacts are stored in a JSON file for persistence and can be exported to CSV. The project focuses on functions, nested dictionaries, validation, error handling, and file I/O.

---

##  Features

- Add new contacts with name, phone, email, address, and group
- Partial and case-insensitive search by name or phone
- Update specific fields of an existing contact
- Delete contacts with confirmation
- Display all contacts in a formatted table
- Export contacts to CSV (`export_to_csv`)
- Auto-save to `contacts_data.json` after changes
- Statistics: total contacts and contacts per group
- Basic unit tests for validation functions

---

##  Data Structure

Contacts are stored in a nested dictionary in JSON format:

```json
{
  "Name": {
    "phone": "...",
    "email": "...",
    "address": "...",
    "group": "...",
    "created_at": "...",
    "updated_at": "..."
  }
}
```

---

##  What I Learned

- Functions for modular design (`def`)
- Dictionaries and nested dictionaries for structured data
- String methods like `.strip()` and `.lower()` for normalization
- File I/O with JSON and CSV
- Basic regex for email and phone validation
- try-except for graceful error handling
- Writing simple unit tests with `unittest`

---

##  How to Run

1. Open a terminal and navigate to the project folder:

```bash
cd week3-contact-manager
```

2. Run the contact manager:

```bash
python contacts_manager.py
```

3. To run unit tests:

```bash
python -m unittest test_contacts.py
```

---

##  Sample Menu & Output

```
============================================================
                    CONTACT MANAGEMENT SYSTEM
============================================================
1. Add contact
2. Search contacts
3. Update contact
4. Delete contact
5. Display all contacts
6. Export to CSV
7. Show statistics
8. Exit (auto-save)
============================================================
Enter your choice (1-8):
```

---

##  Sample contacts_data.json

The program creates `contacts_data.json` automatically with sample contacts if the file is not present.

---

##  Challenges & Solutions

- Validation complexity: Implemented simple but robust phone and email checks to catch common errors.
- File persistence: Ensured JSON is created and saved after every change to avoid data loss.
- Partial search: Implemented case-insensitive search for better UX.

---

##  Project Files

```
week3-contact-manager/
│── contacts_manager.py
│── contacts_data.json
│── test_contacts.py
│── README.md
│── requirements.txt
└── .gitignore
```

---

##  Notes

- This project uses only Python standard libraries; `requirements.txt` is intentionally minimal.
- For production use, validations can be improved and additional fields (birthday, notes) can be added.

---

**Author**: Python Internship Developer
