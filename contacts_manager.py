# ============================================================================
# PROJECT: Contact Management System
# AUTHOR: Python Internship Developer
# DESCRIPTION: Menu-driven contact manager using functions and dictionaries.
#              Supports add/search/update/delete/display/export and JSON
#              persistence. Beginner-friendly, with validation and error handling.
# ============================================================================

import os
import sys
import io
import json
import csv
import re
from datetime import datetime

# Ensure Unicode-friendly output on Windows terminals
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Default data file path
DATA_FILE = os.path.join(os.path.dirname(__file__), 'contacts_data.json')

# ============================================================================
# VALIDATION HELPERS
# ============================================================================

def validate_phone(phone: str) -> bool:
    """Validate phone number.

    Accepts flexible formats (spaces, dashes, parentheses, +).
    Extract digits and ensure length is between 10 and 15.
    Returns True if valid, False otherwise.
    """
    if not isinstance(phone, str):
        return False
    digits = re.sub(r"[^0-9]", "", phone)
    return 10 <= len(digits) <= 15


def validate_email(email: str) -> bool:
    """Basic email validation using regex.

    This is not exhaustive but sufficient for beginner projects.
    Returns True if matches simple pattern, else False.
    """
    if not isinstance(email, str) or not email.strip():
        return False
    pattern = r'^[\w\.-]+@[\w\.-]+\.[A-Za-z]{2,}$'
    return re.match(pattern, email.strip()) is not None

# ============================================================================
# FILE I/O
# ============================================================================

def load_from_file(path: str = DATA_FILE) -> dict:
    """Load contacts from JSON file. Return empty dict if file missing or invalid."""
    try:
        if not os.path.exists(path):
            # Create an empty file with sample contact
            sample = {
                "Alice Johnson": {
                    "phone": "+1 555-123-4567",
                    "email": "alice@example.com",
                    "address": "123 Maple Street",
                    "group": "Friends",
                    "created_at": datetime.now().isoformat(),
                    "updated_at": datetime.now().isoformat()
                }
            }
            with open(path, 'w', encoding='utf-8') as f:
                json.dump(sample, f, indent=2, ensure_ascii=False)
            return sample

        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            # Ensure keys are strings and values are dicts
            if isinstance(data, dict):
                return data
            else:
                return {}
    except (IOError, json.JSONDecodeError) as e:
        print(f" Error loading contacts: {e}")
        return {}


def save_to_file(contacts: dict, path: str = DATA_FILE) -> None:
    """Save contacts dictionary to JSON file."""
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(contacts, f, indent=2, ensure_ascii=False)
    except IOError as e:
        print(f" Error saving contacts: {e}")

# ============================================================================
# CORE CONTACT OPERATIONS
# ============================================================================

def add_contact(contacts: dict, name: str, phone: str, email: str, address: str = '', group: str = 'General') -> bool:
    """Add a new contact. Returns True on success, False on validation failure.

    - Validates name (non-empty), phone, and email.
    - Stores timestamps for created_at and updated_at.
    - Overwrites only if name already exists (use update_contact to change fields).
    """
    name = name.strip()
    if not name:
        print(" Contact name cannot be empty.")
        return False

    if not validate_phone(phone):
        print(" Invalid phone number. Enter 10-15 digits (may include +, -, spaces).")
        return False

    if not validate_email(email):
        print(" Invalid email address.")
        return False

    now = datetime.now().isoformat()
    contacts[name] = {
        "phone": phone.strip(),
        "email": email.strip(),
        "address": address.strip(),
        "group": group.strip() if group else "General",
        "created_at": now,
        "updated_at": now
    }
    save_to_file(contacts)
    return True


def search_contact(contacts: dict, query: str) -> dict:
    """Search contacts by partial name or phone (case-insensitive).

    Returns a dictionary of matching contacts.
    """
    q = query.strip().lower()
    if not q:
        return {}

    results = {}
    for name, info in contacts.items():
        if q in name.lower():
            results[name] = info
            continue
        # Search phone numbers (digits only)
        phone_digits = re.sub(r"[^0-9]", "", info.get('phone', ''))
        if q in phone_digits:
            results[name] = info
    return results


def update_contact(contacts: dict, name: str, **fields) -> bool:
    """Update fields of an existing contact. Returns True if updated."""
    name = name.strip()
    if name not in contacts:
        print(f" Contact '{name}' not found.")
        return False

    contact = contacts[name]

    # Update phone
    if 'phone' in fields and fields['phone'] is not None:
        if not validate_phone(fields['phone']):
            print(" Invalid phone number. Update failed.")
            return False
        contact['phone'] = fields['phone'].strip()

    # Update email
    if 'email' in fields and fields['email'] is not None:
        if not validate_email(fields['email']):
            print(" Invalid email. Update failed.")
            return False
        contact['email'] = fields['email'].strip()

    # Update other fields
    if 'address' in fields and fields['address'] is not None:
        contact['address'] = fields['address'].strip()
    if 'group' in fields and fields['group'] is not None:
        contact['group'] = fields['group'].strip() or 'General'

    contact['updated_at'] = datetime.now().isoformat()
    contacts[name] = contact
    save_to_file(contacts)
    return True


def delete_contact(contacts: dict, name: str, confirm: bool = True) -> bool:
    """Delete a contact by name. If confirm=True, ask for confirmation interactively.

    Returns True if deleted, False otherwise.
    """
    name = name.strip()
    if name not in contacts:
        print(f" Contact '{name}' not found.")
        return False

    if confirm:
        yn = input(f"Are you sure you want to delete '{name}'? (y/n): ").strip().lower()
        if yn != 'y':
            print("Deletion canceled.")
            return False

    contacts.pop(name, None)
    save_to_file(contacts)
    print(f" Contact '{name}' deleted.")
    return True


def display_all_contacts(contacts: dict) -> None:
    """Display all contacts in a readable table."""
    if not contacts:
        print("No contacts found.")
        return

    print('\n' + '='*80)
    print('CONTACTS'.center(80))
    print('='*80)
    print(f"{'Name':<25} {'Phone':<18} {'Email':<30} {'Group':<10}")
    print('-'*80)
    for name, info in contacts.items():
        print(f"{name:<25} {info.get('phone',''):<18} {info.get('email',''):<30} {info.get('group',''):<10}")
    print('-'*80 + '\n')

# ============================================================================
# EXPORT & STATISTICS
# ============================================================================

def export_to_csv(contacts: dict, filename: str = 'contacts_export.csv') -> None:
    """Export contacts to a CSV file."""
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(['Name', 'Phone', 'Email', 'Address', 'Group', 'Created At', 'Updated At'])
            for name, info in contacts.items():
                writer.writerow([
                    name,
                    info.get('phone',''),
                    info.get('email',''),
                    info.get('address',''),
                    info.get('group',''),
                    info.get('created_at',''),
                    info.get('updated_at','')
                ])
        print(f" Contacts exported to {filename}")
    except IOError as e:
        print(f" Error exporting to CSV: {e}")

def show_statistics(contacts: dict) -> None:
    """Show basic statistics: total contacts and counts per group."""
    total = len(contacts)
    groups = {}
    for info in contacts.values():
        g = (info.get('group') or 'General').strip()
        groups[g] = groups.get(g, 0) + 1

    print('\n' + '='*40)
    print('CONTACT STATISTICS'.center(40))
    print('='*40)
    print(f"Total contacts: {total}")
    print('Contacts per group:')
    for g, count in groups.items():
        print(f"  - {g}: {count}")
    print('='*40 + '\n')

# ============================================================================
# INTERACTIVE MENU
# ============================================================================

def main_menu():
    """Run the interactive menu loop."""
    contacts = load_from_file()

    while True:
        print('\n' + '='*60)
        print('CONTACT MANAGEMENT SYSTEM'.center(60))
        print('='*60)
        print('1. Add contact')
        print('2. Search contacts')
        print('3. Update contact')
        print('4. Delete contact')
        print('5. Display all contacts')
        print('6. Export to CSV')
        print('7. Show statistics')
        print('8. Exit (auto-save)')
        print('='*60)

        choice = input('Enter your choice (1-8): ').strip()

        if choice == '1':
            name = input('Enter full name: ').strip()
            phone = input('Enter phone number: ').strip()
            email = input('Enter email address: ').strip()
            address = input('Enter address (optional): ').strip()
            group = input('Enter group/category (default: General): ').strip() or 'General'
            if add_contact(contacts, name, phone, email, address, group):
                print(f" Contact '{name}' added/updated successfully.")

        elif choice == '2':
            q = input('Enter name or phone to search (partial allowed): ').strip()
            results = search_contact(contacts, q)
            if results:
                print(f"Found {len(results)} result(s):")
                for n, info in results.items():
                    print('-'*40)
                    print(f"Name: {n}")
                    print(f"Phone: {info.get('phone')}")
                    print(f"Email: {info.get('email')}")
                    print(f"Address: {info.get('address')}")
                    print(f"Group: {info.get('group')}")
                    print(f"Created: {info.get('created_at')}")
                    print(f"Updated: {info.get('updated_at')}")
                print('-'*40)
            else:
                print('No matching contacts found.')

        elif choice == '3':
            name = input('Enter the exact name of contact to update: ').strip()
            if name not in contacts:
                print(f" Contact '{name}' not found.")
                continue
            print('Leave a field empty to keep current value.')
            phone = input(f"Phone [{contacts[name]['phone']}]: ").strip() or None
            email = input(f"Email [{contacts[name]['email']}]: ").strip() or None
            address = input(f"Address [{contacts[name].get('address','')}]: ").strip() or None
            group = input(f"Group [{contacts[name].get('group','General')}]: ").strip() or None
            if update_contact(contacts, name, phone=phone, email=email, address=address, group=group):
                print(f" Contact '{name}' updated.")

        elif choice == '4':
            name = input('Enter the exact name of contact to delete: ').strip()
            delete_contact(contacts, name, confirm=True)

        elif choice == '5':
            display_all_contacts(contacts)

        elif choice == '6':
            filename = input('Enter CSV filename (default: contacts_export.csv): ').strip() or 'contacts_export.csv'
            export_to_csv(contacts, filename)

        elif choice == '7':
            show_statistics(contacts)

        elif choice == '8':
            save_to_file(contacts)
            print(' Contacts saved. Exiting...')
            break

        else:
            print(' Invalid choice. Please select a valid option (1-8).')


# Entry point
if __name__ == '__main__':
    try:
        main_menu()
    except KeyboardInterrupt:
        print('\nInterrupted by user. Saving contacts and exiting...')
        # Attempt to save on interrupt
        try:
            contacts = load_from_file()
            save_to_file(contacts)
        except Exception:
            pass
        sys.exit(0)
