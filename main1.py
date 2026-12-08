import re

with open("task1-ru.txt", encoding="utf-8") as file:
    text = file.read()

words = re.findall(r"[А-Яа-яЁёA-Za-z]+(?=,)", text)
brackets = re.findall(r"\[[^\]]*\]", text)

print("Слова, после которых стоит запятая:\n", *words, sep = '\n')
print("\n\nИнформация в квадратных скобках:\n", *brackets, sep = '\n')

