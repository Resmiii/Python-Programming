#Basic function
def greet():
    print("Welcome to Python function!")

greet()
greet()
greet()

# 2. Greeting with name
def greet_user(name):
    print("Hello, ", name)

greet_user("RESHMI")
greet_user("ROSHINI")
greet_user("NARTHANA")

# 3. Square function
def square(num):
    return num * num

result = square(25)
print("Square: ", square(25))
print(25)
print(square(225))

# maximum of two numbers
def get_max(a, b):
    if a > b:
        return a
    else:
        return b

max_value = get_max( 45 ,25)
print("Maximum: ", max_value)
# calling function inside a loop
def greet_user(name):
    print("Hello, " + name + "!")

names = ["RESHH", "SHARRR", "KEVIN"]
for name in names:
    greet_user(name)

# function with default values - Ex. Guest
def greet_default(name="Guest"):
    print("Hello, ", name)


greet_default()
greet_default("Ravi")



