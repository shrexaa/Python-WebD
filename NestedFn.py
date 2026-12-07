def outer(): # function
    print("This is outer function") # print message
    def inner(): # inner function
        print("This is inner function")
    inner() # call inner function
outer() # call outer function

def outer():# function
    a = 10 # local variable
    def inner(): # inner function
        b = 20 # local variable
        print(a + b) # print the sum
    inner() # call inner function
outer() # call outer function