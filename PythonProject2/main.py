from pprint import pprint
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)

fixed_contacts = []
for contact in contacts_list:
    fio_parts = " ".join(contact[:3]).split()
    fio_parts += [""] * (3 - len(fio_parts))
    contact[:3] = fio_parts
    fixed_contacts.append(contact)


phone_pattern = re.compile(
    r"(\+7|8)?\s*\(?(\d{3})\)?[\s-]*(\d{3})[\s-]*(\d{2})[\s-]*(\d{2})(?:\s*\(?(?:доб.|доб|ext)\.?\s*(\d+)\)?)?"
)

for contact in fixed_contacts:
    contact[5] = phone_pattern.sub(
        lambda m: f"+7({m.group(2)}){m.group(3)}-{m.group(4)}-{m.group(5)}"
                  + (f" доб.{m.group(6)}" if m.group(6) else ""),
        contact[5]
    )
merged = {}
for contact in fixed_contacts:
    key = (contact[0], contact[1])
    if key not in merged:
        merged[key] = contact
    else:
        for i in range(len(contact)):
            if merged[key][i] == "" and contact[i] != "":
                merged[key][i] = contact[i]


result_contacts = list(merged.values())

with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(result_contacts)


pprint(result_contacts)