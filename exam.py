print("\nExam eligibility")
a = input("Enter if student has medical cause, Y/N:")
if a=="Y":
    print("Student is allowed to take exam.")
elif a=="N":
    b = int(input("Enter the attendence of the student in percentage:"))
    if b>=75:
        print("Student is allowed to take exam.")
    elif b<75:
        print("Student is not allowed to take exam.")
    else:
        print("Invalid Input")
else:
    print("Invalid input.")