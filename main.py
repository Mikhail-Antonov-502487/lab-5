import re
import csv


def save_to_csv(data, filename='table.csv'):
    fieldnames = data[0].keys()

    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

print('=' * 50)
print('TASK1 : we are searching words')
print('=' * 50)

with open('task1-ru.txt', 'r', encoding='utf-8') as f:
    s = f.read()
    i_str = set(re.findall(r'\bи [а-яА-Я][а-яА-Я]+\b', s))
    s_str = set(re.findall(r'\bс[а-яА-Я]*\b', s))
    print(i_str, len(i_str))
    print(s_str, len(s_str))

print('=' * 50)
print('TASK2 : we are searching scripts')
print('=' * 50)

with open('task2.html', 'r', encoding='utf-8') as f:
    s = f.read()
    script = set(re.findall(r'font-family\s*:\s*([^;}]+)', s))
    print(script)

print('=' * 50)
print('TASK3 : Save data as sorted table')
print('=' * 50)

with open('task3.txt', 'r', encoding='utf-8') as f:
    s = f.read()
    id = r'(?<!\S)[1-9][0-9]*(?!\S)'
    surname = r'\b[A-Z][a-z]+\b'
    email = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]+'
    date_registration = r'\b\d{4}-\d{2}-\d{2}\b'
    site = r'https?://[^\s<>"]+'
    data = [{ 'id' : re.findall(id, s)[i],
              'surname' : re.findall(surname, s)[i],
              'email' : re.findall(email, s)[i],
              'date_registration' : re.findall(date_registration, s)[i],
              'site' : re.findall(site, s)[i]} 
              for i in range(len(re.findall(id, s)))]
    
    save_to_csv(data)