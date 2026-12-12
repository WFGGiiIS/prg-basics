grades = {
    "comp": [90, 95, 45],
    "math": [80, 85, 90],
    "bio": [85, 90, 90]
}


def f(subjects):
    highest_avg = 0
    best_subject = ''
    for subject, grade in subjects.items():
        avg = sum(grade) / len(grade)
        if avg > highest_avg:
            highest_avg = avg
            best_subject = subject
    return best_subject

print(f(grades))