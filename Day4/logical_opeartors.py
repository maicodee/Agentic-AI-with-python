# Operator	Meaning
# and	Both conditions must be True
# or	At least one condition must be True
# not	Reverses True/False


# Primitive data types
age = 21
height = 5.7
name = "Vaishnavi"
is_student = True

# AND operator
if age > 18 and is_student:
    print("Adult student")

# OR operator
if age > 18 or height > 6:
    print("One condition is true")

# NOT operator
if not is_student:
    print("Not a student")
else:
    print("Student")