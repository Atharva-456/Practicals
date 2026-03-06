n = int(input("Enter number of terms: "))

first = 0
second = 1

if n <= 0:
    print("Invalid input")
else:
    for i in range(n):
        print(first, end=" ")
        next = first + second
        first = second
        second = next
