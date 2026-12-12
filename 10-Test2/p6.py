import json

def f(years, course, average_grade):
    with open("prg-basics/10-Test2/data.json", "r") as file:
        data = json.load(file)
    count = 0
    for student in data:
        if student["age"] < years:
            continue
        for course_name in student["studies"]["courses"]:
            if course_name["name"] == course:
                grades = course_name["grades"]
                avg = sum(grades) / len(grades)
                if avg >= average_grade:
                    count += 1
                break
    return count

print(f(21, "statistics", 4))