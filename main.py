#Write a Python program that takes a name as an input 
#from the user and then creates a function that 
#accepts the same name as a parameter and introduces the user.
name=str(input("Please enter your name:"))
def introduice(name):
    print("My name is",name)
introduice(name)