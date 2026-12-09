
# Calculates the number of blocks needed for a pyramid
def blocks(n):
    return 0 if n <= 0 else blocks(n - 1) + n


# Calculates the sum of the digits in an integer
def sum_of_digits(n):
    n = abs(n)
    if n < 10:
        return n
    return sum_of_digits(n // 10) + n % 10


# Calculates the factorial of a number
def factorial(n):
    if n < 0:
        raise ValueError("Number cannot be negative")
    if n == 0:
        return 1
    return factorial(n - 1) * n


# Checks whether a string is a palindrome
def is_palindrome(s):
    if len(s) <= 1:
        return True
    return s[0] == s[-1] and is_palindrome(s[1:-1])


# Counts down to BOOM
def print_count_down(n):
    if n <= 0:
        print("BOOM")
    else:
        print(n)
        print_count_down(n - 1)


# Test the blocks function
print("Blocks:")
print(blocks(8))
print(blocks(0))
print(blocks(-1))
print(blocks(1))

# Test the sum of digits function
print("\nSum of digits:")
print(sum_of_digits(1234))
print(sum_of_digits(-48729))
print(sum_of_digits(0))

# Test the factorial function
print("\nFactorial:")
print(factorial(5))
print(factorial(4))
print(factorial(0))

# Test the palindrome function
print("\nPalindromes:")
print(is_palindrome("racecar"))
print(is_palindrome("hello"))
print(is_palindrome("madam"))

# Test the countdown function
print("\nCountdown:")
print_count_down(5)
