n = int(input())
students = []
tests_taken = {}
#creates list consisting of all students and their scores in all tests taken by them
for loop_count in range(n):
    info = input().split()
    student_name = info[0]
    student = {'student_name': student_name,}
    for test in info[1:]:
        test_id = ''
        test_score = ''
        for char in test:
            if char.isalpha():
                test_id += char
            elif char != ':':
                test_score += char
        test_score = float(test_score)
        tests_taken[test_id] = True
        student[test_id] = test_score
    students.append(student)

students_averages = {}
for student in students:
    #displaying averages
    #working with dictionary {student_name: name, test_id: test_score,...}
    sum_ = 0
    i = 0
    for key, value in student.items():
        if key != 'student_name':
            sum_ += value
            i += 1
    average = sum_/i
    students_averages[student['student_name']] = average

students_averages = dict(sorted(students_averages.items()))
for student, average in students_averages.items():
    print(student, average)

tests_taken_sorted = sorted(tests_taken.keys())
for key in tests_taken_sorted:
    sum_ = 0
    i = 0
    for student in students:
        if key in student:
            sum_ += student[key]
            i += 1
    average = sum_/i
    print(key, average)