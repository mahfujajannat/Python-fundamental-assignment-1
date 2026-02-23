
# Question1
name = "Marjia"           
age = 22
cgpa = 3.77          
student = True


print(f"name data type: {type(name)}")
print(f"age data type: {type(age)}")
print(f"cgpa data type: {type(cgpa)}")
print(f"student data type: {type(student)}")

print(" ")
print("Ans to The Question 1 (B)")
print(" ")

# Type
str1 = "123"
int1 = int(str1)
print(f"String '123' to integer: {int1}")

num2 = 456
str2 = str(num2)
print(f"Integer 456 to string: '{str2}'")

float3 = 3.99
int3 = int(float3)
print(f"Float 3.99 to int: {int3}")
# When converting a float to int, the decimal part  rounded hocchena

bool1 = bool(1)
bool0 = bool(0)
print(f"Integer 1 to boolean: {bool1}")
print(f"Integer 0 to boolean: {bool0}")


# Question 2
a = 17
b = 5
print(" ")
print(f"Addition {a}+{b}: {a + b}")
print(f"Subtraction {a}-{b}: {a - b}")
print(f"Multiplication {a}*{b}: {a * b}")        
print(f"Division {a}/{b}: {a / b}")
print(" ")
print(f"Floor Division {a}//{b}: {a // b}")
print(f"Modulus {a}%{b}: {a % b}")
print(" ")
print(f"Power {a}**{b}: {a ** b}")
print(" ")
print(f"Is {a} > {b}? {a > b}")
print(f"Is {a} == {b}? {a == b}")
print(f"Is {a} != {b}? {a != b}")



# Question 3 A

text = "python programming"

print(f"Uppercase: {text.upper()}")
print(f"Title Case: {text.title()}")

new_text = text.replace("programming", "language")
print(f"Replaced: {new_text}")
print(f"Total number of characters: {len(text)}")

# Question 3 (B)
name1 = "Marjia"         
age = 22
gpa = 3.77                
print(f"My name is {name1}, I am {age} years old, and my GPA is {gpa}")

# Question 4 (A)

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid age")
elif age > 18:
    print("You are an adult")
elif 13 <= age <= 17:
    print("You are a teenager")
else:
    print("You are a child")

# Question 4 (B)

num = int(input("Enter a number to check Even/Odd: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Question 4 (C)

mark = int(input("Enter your mark (0-100): "))

if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 90:
    print("Grade: A+")
elif mark >= 80:
    print("Grade: A")
elif mark >= 70:
    print("Grade: B")
elif mark >= 60:
    print("Grade: C")
elif mark >= 50:
    print("Grade: D")
else:
    print("Grade: F")

# Question 4 (D)

correct_user = "admin"
correct_pass = "1234"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_user and password == correct_pass:
        print(f"Login successful! Welcome, {username}.")
        break
    elif username == correct_user and password != correct_pass:
        print("Incorrect password. Try again.")
        attempts += 1
    else:
        print("User not found.")
        attempts += 1

if attempts == max_attempts:
    print("Account locked.")

# Question 5

pin_number = 1234
balance = 10000
is_active = True

atm_user = input("Enter ATM Username: ")
atm_pass = input("Enter ATM Password: ")

if atm_user == "admin" and atm_pass == "1234":
    is_active = True
else:
    is_active = False
    print("Account is disabled.")

if is_active:
    attempts = 3
    while attempts > 0:
        input_pin = int(input("Enter your 4-digit PIN: "))
        if input_pin == pin_number:
            print("PIN Accepted.")
            request = int(input("Enter amount to withdraw: "))
            if request > balance:
                print("Insufficient balance.")
            elif request < 500:                    
                print("Minimum withdrawal amount is 500.")
            else:
                balance -= request
                print(f"Withdrawal successful! New balance: {balance}")
                break
        else:
            attempts -= 1
            if attempts > 0:
                print(f"Wrong PIN. Attempts remaining: {attempts}")
            else:
                print("Card blocked!")

# Question 6 (A)

print("Numbers 1‑20:")
for i in range(1, 21):
    print(i)

print(" ")

print("Multiplication Table of 7:")
for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")

print(" ")

total_sum = 0
for i in range(1, 101):
    total_sum += i
print(f"Sum of 1‑100: {total_sum}")

print(" ")
print("Even numbers 1‑50:")
for i in range(2, 51, 2):
    print(i)

print(" ")

fruits = ['apple', 'banana', 'cherry', 'mango', 'grape']
print("Fruits List:")
for index, fruit in enumerate(fruits):
    print(f"{index + 1}. {fruit}")

print(" ")

# Question 6 (B)

print("\nCountdown 10 to 1:")
count = 10
while count >= 1:
    print(count)
    count -= 1

print()

total = 0
while True:
    num = int(input("Enter a positive number (0 or negative to stop): "))
    if num <= 0:
        break
    total += num
print(f"Total sum of valid numbers: {total}")

print()

print("\nBlast off Sequence:")
timer = 10
while timer >= 0:
    if timer == 0:
        print("Blast off!!!")
    else:
        print(timer)
    timer -= 1

print()

print("\nFirst 10 Multiples of 6:")
counter = 1
while counter <= 10:
    print(6 * counter)
    counter += 1