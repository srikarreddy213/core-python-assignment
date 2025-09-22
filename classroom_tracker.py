def calculate_average(marks):
    total = 0
    count = 0
    for m in marks:
        total = total + m
        count = count + 1
    average = total / count
    return average

students = {"John": [85, 78, 92], "Alice": [88, 79, 95], "Bob": [70, 75, 80]}

averages = {}
for name in students:
    avg = calculate_average(students[name])
    averages[name] = avg

print("Average Marks:", averages)

top_student = None
top_marks = 0
for name in averages:
    if averages[name] > top_marks:
        top_marks = averages[name]
        top_student = name

print("Top Performer:", top_student)
