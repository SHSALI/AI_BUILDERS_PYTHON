def my_function():
    print("Hello from my_function!")

my_function()  # call the function to execute the code inside it

temp1 = 77
celsius1 = (temp1 - 32) * 5/9
print(celsius1)

temp2 = 32
celsius2 = (temp2 - 32) * 5/9
print(celsius2)

temp3 = 100
celsius3 = (temp3 - 32) * 5/9
print(celsius3)

def fahrenheit_to_celsius(temp):
    celsius = (temp - 32) * 5/9
    return celsius

# parameter: the variable in the function definition
# argument: the value passed when calling the function
print(fahrenheit_to_celsius(77))
print(fahrenheit_to_celsius(32))
print(fahrenheit_to_celsius(100))

def my_name(name, country="Bahrain"):
    print("Hello " + name + " from " + country)

my_name("Sayed Hussain Ali", "Manama") # Sayed Hussain Ali is the argument, and name is the parameter
# "Sayed Hussain Ali" is the argument, and name is the parameter