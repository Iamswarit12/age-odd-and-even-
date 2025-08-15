a = int(input("Enter your real age when it was the jan 1st"))
y = int(input("Enter the year you were born"))

if 2025 - y == a:
    print("you have typed in your write age, good job!")
else:
    print("naughty naughty. You did not type in your correct age!")

if a % 2 == 0:
    print("And your age in is a even number.")
else:
    print("your age is a odd number")