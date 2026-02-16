# Stage 3: Student Grade Calculator
    # Task: Calculate student grade based on marks in 3 subjects.
    # Input: Student name, 3 subject marks (0-100)
    # Calculate:
    # Total marks
    # Percentage = (total/300) * 100
            # Grade Logic:
            # A: >= 75%
            # B: >= 60%
            # C: >= 40%
            # F: < 40%
            # Output: Name, Total, Percentage, Grade
student_name=input("Enter your Name:")
physics=int(input("Enter your Physics mark:"))
chemistry=int(input("Enter your Chemistry mark:"))
maths=int(input("Enter your Maths mark:"))
#total calculation
total_marks=physics+chemistry+maths
print("Total Marks:",total_marks,"/300")
#percentage calculation
percentage=((total_marks/(3*100))*100)
print(f"Percentage:{percentage:.2f}%")

#grade
if percentage>=75:
    print("A")
elif percentage>=60:
    print("B")
elif percentage>=40:
    print("C")
elif percentage<=40:
    print("D")