
# Normal if else

# Height = int(input("what is your height?\n"))

# if Height > 5:
#     print("you are allowed")
# else:
#     print("your are not allowed")


# Nested if else    

Height = int(input("what is your height?\n"))
Age = int(input("what is your age"))

if Height > 5:
    print("you are allowed")
    if Age > 18:
        print("You have to pay 100rs")
    else:
        print("You have to pay 50rs")    
else:
    print("your are not allowed")