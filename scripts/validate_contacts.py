#!/usr/bin/env python3
"""
Contact CSV Validator
Validates your contact list before importing to n8n workflow
"""

import csv
import re
import sys
from typing import List, Dict, Tuple
from urllib.parse import urlparse


def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_linkedin_url(url: str) -> bool:
    """Validate LinkedIn URL format"""
    if not url:
        return False

    parsed = urlparse(url)
    return (
        parsed.netloc in ['linkedin.com', 'www.linkedin.com'] and
        '/in/' in parsed.path
    )


def validate_csv(file_path: str) -> Tuple[List[Dict], List[Dict], List[str]]:
    """
    Validate CSV file and return valid contacts, invalid contacts, and errors

    Returns:
        (valid_contacts, invalid_contacts, errors)
    """
    valid_contacts = []
    invalid_contacts = []
    errors = []

    required_fields = ['name', 'email', 'linkedin_url']

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            # Check if required columns exist
            if not all(field in reader.fieldnames for field in required_fields):
                missing = [f for f in required_fields if f not in reader.fieldnames]
                errors.append(f"Missing required columns: {', '.join(missing)}")
                return [], [], errors

            for row_num, row in enumerate(reader, start=2):  # Start at 2 (header is row 1)
                contact_errors = []

                # Validate name
                if not row.get('name', '').strip():
                    contact_errors.append(f"Row {row_num}: Missing name")

                # Validate email
                email = row.get('email', '').strip()
                if not email:
                    contact_errors.append(f"Row {row_num}: Missing email")
                elif not validate_email(email):
                    contact_errors.append(f"Row {row_num}: Invalid email format: {email}")

                # Validate LinkedIn URL
                linkedin_url = row.get('linkedin_url', '').strip()
                if not linkedin_url:
                    contact_errors.append(f"Row {row_num}: Missing LinkedIn URL")
                elif not validate_linkedin_url(linkedin_url):
                    contact_errors.append(f"Row {row_num}: Invalid LinkedIn URL: {linkedin_url}")

                # Categorize contact
                if contact_errors:
                    errors.extend(contact_errors)
                    invalid_contacts.append({
                        'row': row_num,
                        'data': row,
                        'errors': contact_errors
                    })
                else:
                    valid_contacts.append(row)

    except FileNotFoundError:
        errors.append(f"File not found: {file_path}")
    except Exception as e:
        errors.append(f"Error reading file: {str(e)}")

    return valid_contacts, invalid_contacts, errors


def check_duplicates(contacts: List[Dict]) -> Dict[str, List[int]]:
    """Check for duplicate emails or LinkedIn URLs"""
    email_map = {}
    linkedin_map = {}

    for idx, contact in enumerate(contacts, start=2):
        email = contact.get('email', '').strip().lower()
        linkedin = contact.get('linkedin_url', '').strip().lower()

        if email:
            if email not in email_map:
                email_map[email] = []
            email_map[email].append(idx)

        if linkedin:
            if linkedin not in linkedin_map:
                linkedin_map[linkedin] = []
            linkedin_map[linkedin].append(idx)

    duplicates = {}

    for email, rows in email_map.items():
        if len(rows) > 1:
            duplicates[f"Email: {email}"] = rows

    for linkedin, rows in linkedin_map.items():
        if len(rows) > 1:
            duplicates[f"LinkedIn: {linkedin}"] = rows

    return duplicates


def main():
    if len(sys.argv) < 2:
        print("Usage: python validate_contacts.py <csv_file_path>")
        sys.exit(1)

    file_path = sys.argv[1]

    print("=" * 80)
    print("CONTACT CSV VALIDATOR")
    print("=" * 80)
    print(f"\nValidating: {file_path}\n")

    # Validate contacts
    valid_contacts, invalid_contacts, errors = validate_csv(file_path)

    # Check for duplicates
    duplicates = check_duplicates(valid_contacts)

    # Print results
    print("VALIDATION RESULTS:")
    print("-" * 80)
    print(f"✓ Valid contacts:   {len(valid_contacts)}")
    print(f"✗ Invalid contacts: {len(invalid_contacts)}")
    print(f"⚠ Duplicates found: {len(duplicates)}")
    print()

    if invalid_contacts:
        print("INVALID CONTACTS:")
        print("-" * 80)
        for contact in invalid_contacts[:10]:  # Show first 10
            print(f"\nRow {contact['row']}: {contact['data'].get('name', 'N/A')}")
            for error in contact['errors']:
                print(f"  - {error}")

        if len(invalid_contacts) > 10:
            print(f"\n... and {len(invalid_contacts) - 10} more invalid contacts")
        print()

    if duplicates:
        print("DUPLICATES FOUND:")
        print("-" * 80)
        for key, rows in list(duplicates.items())[:10]:  # Show first 10
            print(f"{key}: Rows {rows}")

        if len(duplicates) > 10:
            print(f"\n... and {len(duplicates) - 10} more duplicates")
        print()

    if errors and not invalid_contacts:
        print("ERRORS:")
        print("-" * 80)
        for error in errors:
            print(f"  - {error}")
        print()

    # Final verdict
    print("=" * 80)
    if valid_contacts and not invalid_contacts and not duplicates:
        print("✓ ALL CONTACTS VALID! Ready to import.")
        sys.exit(0)
    elif valid_contacts:
        print("⚠ SOME ISSUES FOUND. Review above before importing.")
        print(f"  You can proceed with {len(valid_contacts)} valid contacts.")
        sys.exit(1)
    else:
        print("✗ NO VALID CONTACTS FOUND. Fix errors and try again.")
        sys.exit(1)


if __name__ == "__main__":
    main()
