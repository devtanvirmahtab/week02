
print('------ RESULT MANAGEMENT  -----')
print('======================================')

student_count = int(input('Enter total students: '))

total = 0
highest = -1
lowest = 101

passed = 0
failed = 0
a_plus = 0

highest_name = ''
lowest_name = ''

students = []

if student_count <= 0:
    print('কোনো শিক্ষার্থী নেই')

else:

    for i in range(student_count):

        print(f'\nStudent {i + 1}')

        name = input('Enter student name: ')

        while True:

            marks = int(input('Enter marks (0-100): '))

            if marks >= 0 and marks <= 100:
                break

            else:
                print('Invalid marks! Enter between 0-100.')


        if marks >= 80:
            grade = 'A+'
            gpa = 5.00
            a_plus += 1

        elif marks >= 70:
            grade = 'A'
            gpa = 4.00

        elif marks >= 60:
            grade = 'A-'
            gpa = 3.50

        elif marks >= 50:
            grade = 'B'
            gpa = 3.00

        elif marks >= 40:
            grade = 'C'
            gpa = 2.00

        elif marks >= 33:
            grade = 'D'
            gpa = 1.00

        else:
            grade = 'F'
            gpa = 0.00


        total += marks


        if marks >= 33:
            passed += 1
        else:
            failed += 1

   
        if marks > highest:
            highest = marks
            highest_name = name

   
        if marks < lowest:
            lowest = marks
            lowest_name = name

    
        students.append([name, marks, grade, gpa])

    # -----------------------------
    #        Student Result 
    # -----------------------------

    print('\n')
    print('=' * 55)
    print('              STUDENT RESULT')
    print('=' * 55)

    print(f'{"Name":<12} {"Marks":<10} {"Grade":<10} {"GPA":<10}')
    print('-' * 55)

    for student in students:

        name, marks, grade, gpa = student

        print(f'{name:<12} {marks:<10} {grade:<10} {gpa:<10.2f}')

    print('-' * 55)

    # -----------------------------
    #         Summary
    # -----------------------------

    average = total / student_count

    print('\n')
    print('=' * 40)
    print('           RESULT SUMMARY')
    print('=' * 40)

    print(f'Total Students : {student_count}')
    print(f'Average Marks  : {average:.2f}')
    print(f'Highest Marks  : {highest} ({highest_name})')
    print(f'Lowest Marks   : {lowest} ({lowest_name})')
    print(f'Passed         : {passed}')
    print(f'Failed         : {failed}')
    print(f'A+ Students    : {a_plus}')
