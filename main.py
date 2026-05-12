import csv
import re


INPUT_FILE = 'phonebook_raw.csv'
OUTPUT_FILE = 'phonebook.csv'


def normalize_name(row):
    full_name = ' '.join(row[:3]).split()
    row[:3] = full_name[:3] + [''] * (3 - len(full_name))
    return row


def normalize_phone(row):
    pattern = re.compile(
        r'(?:\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})'
        r'(?:\s*\(?(?:доб\.?)\s*(\d+)\)?)?'
    )
    row[5] = pattern.sub(
        lambda match: (
            f'+7({match.group(1)}){match.group(2)}-'
            f'{match.group(3)}-{match.group(4)}'
            f'{f" доб.{match.group(5)}" if match.group(5) else ""}'
        ),
        row[5],
    )
    return row


def merge_duplicates(contacts):
    merged_contacts = {}

    for contact in contacts:
        key = tuple(contact[:2])

        if key not in merged_contacts:
            merged_contacts[key] = contact
            continue

        merged_contacts[key] = [
            old_value or new_value
            for old_value, new_value in zip(merged_contacts[key], contact)
        ]

    return list(merged_contacts.values())


def fix_phonebook():
    with open(INPUT_FILE, encoding='utf-8') as file:
        rows = list(csv.reader(file, delimiter=','))

    header = rows[0]
    contacts = rows[1:]

    normalized_contacts = [
        normalize_phone(normalize_name(contact))
        for contact in contacts
    ]
    result = [header] + merge_duplicates(normalized_contacts)

    with open(OUTPUT_FILE, 'w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file, delimiter=',')
        writer.writerows(result)


if __name__ == '__main__':
    fix_phonebook()
