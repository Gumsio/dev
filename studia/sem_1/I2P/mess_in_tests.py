n, s = [int(x) for x in input().split()]
alias = {}
student_grades = {}
finals = {}

for i in range(n):
    name, id = input().split()
    alias[name] = name
    alias[id] = name

k = int(input())
for test_counter in range(k):
    info = input().split()
    size = len(info)
    if size == 3:
        string, redundant, points = info
    else:
        string, points = info
    if string in alias:
        student_id = alias[string]
    else:
        student_id = alias[string.lstrip('inf')]
    if student_id not in student_grades:
        student_grades[student_id] = []
    obt_pts, all_pts = points.split('/')
    average = int(obt_pts) / int(all_pts)
    match average:
        case average if average < 0.5:
            grade = 2
        case average if average < 0.7:
            grade = 3
        case average if average < 0.9:
            grade = 4
        case _:
            grade = 5
    student_grades[student_id].append(grade)

for student_id in alias.values():
    if student_id not in student_grades:
        student_grades[student_id] = []
    while len(student_grades[student_id]) < s:
        student_grades[student_id].append(0)
    average = sum(student_grades[student_id]) / s
    match average:
        case average if average < 3:
            final_grade = 2
        case average if average < 3.5:
            final_grade = 3
        case average if average < 4.5:
            final_grade = 4
        case _:
            final_grade = 5
    finals[student_id] = final_grade
    
sorted_finals = list(sorted(finals.items()))
for pair in sorted_finals:
    name, grade = pair
    print(name, grade)