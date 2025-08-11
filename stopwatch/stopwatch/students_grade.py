score = int(input("Enter the student score (0-100): "))

if score >= 90:
    grade = 'A'
elif 80 <= score < 90:
    grade = 'B'
elif 70 <= score < 80:
    grade = 'C'
elif 60 <= score < 70:
    grade = 'D'
elif 50 <= score < 60:
    grade = 'E'
elif 0 <= score < 50:
    grade = 'F'   
else:
    grade = 'Invalid'

print(f"The student grade is {grade}")


multiple = "enter a number to check if it is a multiple of 3 or 5: "''''''
multiple = int(input("Enter a number to check if it is a multiple of 3 or 5:"))
if multiple % 3 == 0 and multiple % 5 == 0:
    print(f"{multiple} is a multiple of both 3 or 5.")
elif multiple % 3 == 0:
    print(f"{multiple} is a multiple of 3.")