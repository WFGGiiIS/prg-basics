import re

with open("08-FileHandling/email.txt", "r") as file:
    pattern1 = r'From: Jan Kowalski <([^<>][^0-9][^\n]*)>'
    pattern2 = r'To: Anna Nowak <([^<>][^0-9]*)>'
    u = file.read()
    matches = re.findall(pattern2, u)
    matches2 = re.findall(pattern1, u)
    print(matches, matches2)
    