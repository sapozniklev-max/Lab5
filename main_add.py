import re

with open("task_add.txt", encoding="utf-8") as file:
    text = file.read()

dates = re.findall(
    r"(?<![A-Za-z0-9])(?:\d{4}[-/.]\d{1,2}[-/.]\d{1,2}|\d{1,2}[-/.]\d{1,2}[-/.]\d{4})(?![A-Za-z0-9])",
    text,
)

phones = re.findall(
    r"(?<![A-Za-z0-9])\+\d[\d()\-]{7,}\d(?![A-Za-z0-9])",
    text,
)

files = re.findall(
    r"(?<![A-Za-z0-9])[A-Za-z0-9_()\-]+\.[A-Za-z0-9]*[A-Za-z][A-Za-z0-9]*(?![A-Za-z0-9])",
    text,
)

print("Даты:\n", *dates, sep = '\n')

print()
print("Названия файлов:\n", *files, sep = '\n')


print()
print("Телефонные номера:\n", *phones, sep = '\n')
