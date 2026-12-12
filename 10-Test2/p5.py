def f(first_letter, last_letter):
    results = []
    with open("prg-basics/10-Test2/data.txt", "r", encoding="UTF-8") as file:
        text = file.read()
        words = text.split()
        for word in words:
            if word.startswith(first_letter) and word.endswith(last_letter):
                results.append(word)
        return results

print(f("s", "k"))