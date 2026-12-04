
students = int(input("Enter number of students: "))

total = 0
highest = -1
lowest = 101

pass_count = 0
fail_count = 0
a_plus_count = 0

highest_name = ""
lowest_name = ""

if students == 0:
    print("কোনো শিক্ষার্থী নেই")

else:

    print("\n---------- Student Results ----------")
    print(f"{'Name':<10} {'Marks':<10} {'Grade':<10} {'GPA':<10}")
    print("-" * 42)

    for i in range(students):

        name = input(f"\nEnter student {i + 1} name: ")
        marks = int(input("Enter marks: "))

        # Validate marks
        while marks < 0 or marks > 100:
            print("Invalid marks! Enter marks between 0 and 100.")
            marks = int(input("Enter marks again: "))

        # Grade calculation
        if marks >= 80:
            grade = "A+"
            gpa = 5.00
            a_plus_count += 1

        elif marks >= 70:
            grade = "A"
            gpa = 4.00

        elif marks >= 60:
            grade = "A-"
            gpa = 3.50

        elif marks >= 50:
            grade = "B"
            gpa = 3.00

        elif marks >= 40:
            grade = "C"
            gpa = 2.00

        elif marks >= 33:
            grade = "D"
            gpa = 1.00

        else:
            grade = "F"
            gpa = 0.00

        # Print student result
        print(f"{name:<10} {marks:<10} {grade:<10} {gpa:<10.2f}")

        # Calculate total
        total += marks

        # Pass and fail count
        if marks >= 33:
            pass_count += 1
        else:
            fail_count += 1

        # Highest marks
        if marks > highest:
            highest = marks
            highest_name = name

        # Lowest marks
        if marks < lowest:
            lowest = marks
            lowest_name = name

    # Summary
    average = total / students

    print("\n========== Class Summary ==========")

    print(f"Average Marks : {average:.2f}")
    print(f"Highest Marks : {highest_name} ({highest})")
    print(f"Lowest Marks  : {lowest_name} ({lowest})")
    print(f"Total Pass    : {pass_count}")
    print(f"Total Fail    : {fail_count}")
    print(f"A+ Students   : {a_plus_count}")
