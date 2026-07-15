# Challenge 1: Sum of Two Numbers

def sum_of_two_numbers():
    """Take two numbers as input and print their sum."""
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 + num2
        print(f"Sum of {num1} and {num2} = {result}")
        return result
    except ValueError:
        print("Invalid input! Please enter valid numbers.")
        return None

# Challenge 2: Odd or Even Checker

def odd_or_even_checker(number):
    """Check if a number is odd or even."""
    if number % 2 == 0:
        return f"{number} is Even"
    else:
        return f"{number} is Odd"

# Challenge 3: Factorial Calculation

def factorial_loop(n):
    """Calculate factorial using a loop."""
    if n < 0:
        return "Factorial is not defined for negative numbers."
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def factorial_recursion(n):
    """Calculate factorial using recursion."""
    if n < 0:
        return "Factorial is not defined for negative numbers."
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursion(n - 1)

# Challenge 4: Fibonacci Sequence

def fibonacci_sequence(n):
    """Generate first n numbers of Fibonacci sequence."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]

    fib = [0, 1]
    for i in range(2, n):
        fib.append(fib[i - 1] + fib[i - 2])
    return fib

# Challenge 5: String Reverse

def string_reverse(text):
    """Reverse a user-input string."""
    return text[::-1]

# Challenge 6: Palindrome Check

def palindrome_check(word):
    """Check if a word is the same forward and backward."""
    # Remove spaces and convert to lowercase for better checking
    cleaned = word.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


# Challenge 7: Leap Year Chec

def leap_year_check(year):
    """Check if a given year is a leap year."""
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return f"{year} is a Leap Year"
    else:
        return f"{year} is NOT a Leap Year"


# Challenge 8: Armstrong Number

def is_armstrong_number(num):
    """Check if a number is an Armstrong number."""
    order = len(str(num))
    sum_val = sum(int(digit) ** order for digit in str(num))
    if sum_val == num:
        return f"{num} is an Armstrong Number"
    else:
        return f"{num} is NOT an Armstrong Number"


def find_armstrong_numbers(start, end):
    """Find all Armstrong numbers in a given range."""
    armstrong_list = []
    for num in range(start, end + 1):
        order = len(str(num))
        sum_val = sum(int(digit) ** order for digit in str(num))
        if sum_val == num:
            armstrong_list.append(num)
    return armstrong_list


# Main Execution / Demo

if __name__ == "__main__":
    print("   SUMERIX GLOBAL - PYTHON INTERNSHIP TASK 1")
    print("   Core Python Challenges - Demo")

    # Challenge 1: Sum of Two Numbers
    print("\n[1] SUM OF TWO NUMBERS")
    # sum_of_two_numbers()  # Uncomment to use interactive input
    print(f"Demo: sum_of_two_numbers(10, 20) = {10 + 20}")

    # Challenge 2: Odd or Even
    print("\n[2] ODD OR EVEN CHECKER")
    print(odd_or_even_checker(7))
    print(odd_or_even_checker(10))

    # Challenge 3: Factorial
    print("\n[3] FACTORIAL CALCULATION")
    print(f"Factorial of 5 (loop): {factorial_loop(5)}")
    print(f"Factorial of 5 (recursion): {factorial_recursion(5)}")

    # Challenge 4: Fibonacci
    print("\n[4] FIBONACCI SEQUENCE")
    print(f"First 10 Fibonacci numbers: {fibonacci_sequence(10)}")

    # Challenge 5: String Reverse
    print("\n[5] STRING REVERSE")
    print(f"Reverse of 'Python': {string_reverse('Python')}")
    print(f"Reverse of 'Hello World': {string_reverse('Hello World')}")

    # Challenge 6: Palindrome
    print("\n[6] PALINDROME CHECK")
    print(f"'radar' is palindrome: {palindrome_check('radar')}")
    print(f"'hello' is palindrome: {palindrome_check('hello')}")
    print(f"'A man a plan a canal Panama' is palindrome: {palindrome_check('A man a plan a canal Panama')}")

    # Challenge 7: Leap Year
    print("\n[7] LEAP YEAR CHECK")
    print(leap_year_check(2024))
    print(leap_year_check(2023))
    print(leap_year_check(1900))
    print(leap_year_check(2000))

    # Challenge 8: Armstrong Number
    print("\n[8] ARMSTRONG NUMBER")
    print(is_armstrong_number(153))
    print(is_armstrong_number(123))
    print(f"Armstrong numbers between 1-1000: {find_armstrong_numbers(1, 1000)}")

