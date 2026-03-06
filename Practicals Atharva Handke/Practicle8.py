def add_prefix(name, gender):
    if gender.upper() == 'M':
        print("Mr.", name)
    elif gender.upper() == 'F':
        print("Ms.", name)
    else:
        print("Invalid gender input")

# Taking input from user
name = input("Enter your name: ")
gender = input("Enter your gender (M/F): ")

add_prefix(name, gender)
