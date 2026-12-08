import re

with open("task2.html", encoding="utf-8") as file:
    text = file.read()

colors = re.findall(r"#[0-9a-fA-F]{6}\b", text)

print("Обозначения цветов:\n", *colors, sep = '\n')

