import re

with open("08-FileHandling/email.txt", "r") as file:
    pattern = r'<([^<>][^0-9]*)>'
    u = file.read()
    matches = re.findall(pattern, u)
    if "To:" in matches:
        print(matches)
    