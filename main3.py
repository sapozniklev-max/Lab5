import re
import csv

with open("task3.txt", encoding="utf-8") as file:
    text = file.read()


ids = re.findall(r"(?<!\S)\d+(?!\S)", text)
surnames = re.findall(r"\b[A-Z][a-z]+\b", text)
emails = re.findall(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}", text)
dates = re.findall(r"\d{4}-\d{2}-\d{2}", text)
sites = re.findall(r"https?://\S+", text)

check = [len(i) for i in [ids, surnames, emails, dates, sites]]
if sum(check)/5 == check[0]: print("Все наборы подные! Все обнаруженно!!")

with open("task3_result.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["ID", "Фамилия", "Email", "Дата регистрации", "Сайт"])

    for i in range(len(ids)):
        writer.writerow([ids[i], surnames[i], emails[i], dates[i], sites[i]])

print("Таблица сохранена в файл task3_result.csv")
