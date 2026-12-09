def sum_even(n):
    # Lambda function to check even number
    is_even = lambda x: x % 2 == 0 # Check if the number is even4
    # Base condition
    if n <= 0: # If the number is less than or equal to 0
        return 0
    # Recursive condition
    if is_even(n): # Check if the number is even
        return n + sum_even(n - 1) # Get user input
    else:
        return sum_even(n - 1) # Get user input
n = int(input("Enter a number: ")) # Get user input
result = sum_even(n) # Calculate the sum of even numbers
print("Sum of all even numbers:", result)
