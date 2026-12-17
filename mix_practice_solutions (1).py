"""
MIX PRACTICE - 40 PYTHON PROGRAMS
Run: python mix_practice_solutions.py
Choose a question number (1-40), or 0 to exit.
"""

from collections import Counter
from datetime import datetime
import random
import string


def q1():
    values = [10, 3.14, "Python", True, None, [1, 2], (3, 4), {"a": 1}]
    for value in values:
        print(repr(value), ":", type(value).__name__)


def q2():
    nested = [[1, 2], [3, 4], [5, 6]]
    result = tuple(tuple(row) for row in nested)
    print("Original:", nested)
    print("Tuple of tuples:", result)


def q3():
    values = [1, "a", 2, "b", 1, "a", 3, 2]
    result = list(dict.fromkeys(values))
    print("Without duplicates:", result)


def q4():
    n = int(input("Enter a number: "))
    # A positive power of 2 has exactly one set bit.
    print(n > 0 and (n & (n - 1)) == 0)


def q5():
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Before swapping:", a, b)
    a = a ^ b
    b = a ^ b
    a = a ^ b
    print("After swapping:", a, b)


def q6():
    n = int(input("Enter a number: "))
    print("Divisible by both 4 and 6:", n % 4 == 0 and n % 6 == 0)


def q7():
    units = float(input("Enter electricity units consumed: "))
    # Example slab rates; change these rates if your assignment specifies others.
    if units <= 100:
        bill = units * 1.50
    elif units <= 200:
        bill = 100 * 1.50 + (units - 100) * 2.50
    elif units <= 300:
        bill = 100 * 1.50 + 100 * 2.50 + (units - 200) * 4.00
    else:
        bill = 100 * 1.50 + 100 * 2.50 + 100 * 4.00 + (units - 300) * 5.00
    print(f"Total electricity bill: Rs. {bill:.2f}")


def q8():
    a, b, c = map(float, input("Enter three side lengths: ").split())
    valid = a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a
    print("The sides can form a triangle." if valid else "The sides cannot form a triangle.")


def q9():
    a, b, c = map(float, input("Enter three side lengths: ").split())
    if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
        print("Invalid triangle")
    elif a == b == c:
        print("Equilateral triangle")
    elif a == b or b == c or a == c:
        print("Isosceles triangle")
    else:
        print("Scalene triangle")


def q10():
    balance = float(input("Enter opening balance: "))
    while True:
        print("\n1. Withdraw\n2. Deposit\n3. Balance\n4. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            amount = float(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Enter a positive amount.")
            elif amount > balance:
                print("Insufficient balance.")
            else:
                balance -= amount
                print("Withdrawal successful.")
        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            if amount > 0:
                balance += amount
                print("Deposit successful.")
            else:
                print("Enter a positive amount.")
        elif choice == "3":
            print(f"Current balance: Rs. {balance:.2f}")
        elif choice == "4":
            print("Thank you for using the ATM.")
            break
        else:
            print("Invalid choice.")


def q11():
    income = float(input("Enter annual taxable income (Rs.): "))
    # Example old-style slabs for practice; confirm the slab system/rates required.
    if income <= 250000:
        tax = 0
    elif income <= 500000:
        tax = (income - 250000) * 0.05
    elif income <= 1000000:
        tax = 12500 + (income - 500000) * 0.20
    else:
        tax = 112500 + (income - 1000000) * 0.30
    print(f"Calculated tax (before cess/rebate): Rs. {tax:.2f}")


def q12():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("1. Addition  2. Subtraction  3. Multiplication  4. Division")
    choice = input("Choose operation: ")
    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        print("Result:", "Cannot divide by zero" if b == 0 else a / b)
    else:
        print("Invalid choice")


def q13():
    n = int(input("Print primes up to: "))
    primes = []
    for number in range(2, n + 1):
        is_prime = True
        for divisor in range(2, int(number ** 0.5) + 1):
            if number % divisor == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(number)
    print("Prime numbers:", primes)


def q14():
    n = int(input("Enter a non-negative integer: "))
    if n < 0:
        print("Factorial is not defined for negative integers.")
        return
    result = 1
    for number in range(1, n + 1):
        result *= number
    print(f"{n}! = {result}")


def q15():
    n = int(input("Enter number of terms: "))
    a, b = 0, 1
    series = []
    for _ in range(max(0, n)):
        series.append(a)
        a, b = b, a + b
    print("Fibonacci series:", series)


def q16():
    n = int(input("Enter a number: "))
    digits = str(abs(n))
    power = len(digits)
    total = sum(int(digit) ** power for digit in digits)
    print("Armstrong number" if n >= 0 and total == n else "Not an Armstrong number")


def q17():
    n = int(input("Enter a number: "))
    reversed_number = int(str(abs(n))[::-1]) * (-1 if n < 0 else 1)
    print("Reversed number:", reversed_number)
    print("Palindrome" if n >= 0 and n == reversed_number else "Not a palindrome")


def q18():
    a = int(input("Enter first integer: "))
    b = int(input("Enter second integer: "))
    x, y = abs(a), abs(b)
    while y:
        x, y = y, x % y
    print("GCD:", x)


def q19():
    text = input("Enter a string: ")
    cleaned = text.replace(" ", "").casefold()
    print("Palindrome" if cleaned == cleaned[::-1] else "Not a palindrome")


def q20():
    text = input("Enter a string: ").casefold()
    vowels = sum(1 for ch in text if ch in "aeiou")
    consonants = sum(1 for ch in text if ch.isalpha() and ch not in "aeiou")
    print("Vowels:", vowels)
    print("Consonants:", consonants)


def q21():
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter annual rate (%): "))
    time = float(input("Enter time in years: "))
    simple_interest = principal * rate * time / 100
    compound_amount = principal * (1 + rate / 100) ** time
    compound_interest = compound_amount - principal
    print(f"Simple interest: Rs. {simple_interest:.2f}")
    print(f"Compound interest (annual compounding): Rs. {compound_interest:.2f}")
    print(f"Compound amount: Rs. {compound_amount:.2f}")


def q22():
    n = int(input("Enter a positive integer: "))
    if n <= 0:
        print("Please enter a positive integer.")
    else:
        factors = [i for i in range(1, n + 1) if n % i == 0]
        print("Factors:", factors)


def q23():
    numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))
    unique = sorted(set(numbers), reverse=True)
    if len(unique) < 2:
        print("A second-largest distinct number does not exist.")
    else:
        print("Second-largest number:", unique[1])


def q24():
    first = input("Enter first list items separated by spaces: ").split()
    second = input("Enter second list items separated by spaces: ").split()
    merged = list(dict.fromkeys(first + second))
    print("Merged list without duplicates:", merged)


def q25():
    numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))
    unique = sorted(set(numbers))
    if len(unique) < 2:
        print("Need at least two distinct values.")
    else:
        print("Second-smallest:", unique[1])
        print("Second-largest:", unique[-2])


def q26():
    values = input("Enter list items separated by spaces: ").split()
    k = int(input("Rotate left by how many positions? "))
    if values:
        k %= len(values)
        values = values[k:] + values[:k]
    print("Rotated list:", values)


def q27():
    numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
    even = [n for n in numbers if n % 2 == 0]
    odd = [n for n in numbers if n % 2 != 0]
    print("Even numbers:", even)
    print("Odd numbers:", odd)


def q28():
    first = input("Enter first list items separated by spaces: ").split()
    second = input("Enter second list items separated by spaces: ").split()
    common = list(dict.fromkeys(item for item in first if item in second))
    print("Common elements:", common)


def q29():
    values = tuple(input("Enter tuple elements separated by spaces: ").split())
    print("Frequency:", dict(Counter(values)))


def q30():
    first = set(input("Enter elements of first set separated by spaces: ").split())
    second = set(input("Enter elements of second set separated by spaces: ").split())
    print("Union:", first | second)
    print("Intersection:", first & second)
    print("Difference (first - second):", first - second)


def q31():
    first = set(input("Enter elements of the possible subset: ").split())
    second = set(input("Enter elements of the main set: ").split())
    print("First set is a subset of second:", first.issubset(second))


def q32():
    sentence = input("Enter a sentence: ").casefold()
    words = sentence.split()
    print("Word frequency:", dict(Counter(words)))


def q33():
    keys = input("Enter keys separated by spaces: ").split()
    values = input("Enter values separated by spaces: ").split()
    if len(keys) != len(values):
        print("The number of keys and values must be equal.")
    else:
        result = dict(zip(keys, values))
        print("Dictionary:", result)


def q34():
    data = {"Apple": 40, "Banana": 20, "Mango": 60, "Orange": 30}
    sorted_data = dict(sorted(data.items(), key=lambda item: item[1]))
    print("Original dictionary:", data)
    print("Sorted by values (ascending):", sorted_data)


def q35():
    filename = input("Enter text filename (e.g. input.txt): ")
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
        print("Lines:", len(content.splitlines()))
        print("Words:", len(content.split()))
        print("Characters:", len(content))
    except FileNotFoundError:
        print("Error: file not found.")


def q36():
    source = input("Enter source filename: ")
    destination = input("Enter destination filename: ")
    try:
        with open(source, "r", encoding="utf-8") as infile:
            lines = infile.readlines()
        # Even-numbered lines are 2, 4, 6, ... (human counting).
        with open(destination, "w", encoding="utf-8") as outfile:
            outfile.writelines(line for index, line in enumerate(lines, start=1) if index % 2 == 0)
        print("Even-numbered lines copied successfully.")
    except FileNotFoundError:
        print("Error: source file not found.")


def q37():
    try:
        number = int(input("Enter an integer: "))
        print("You entered:", number)
    except ValueError:
        print("Invalid input. Please enter a whole number.")


def q38():
    filename = input("Enter filename to read: ")
    try:
        with open(filename, "r", encoding="utf-8") as file:
            print(file.read())
    except FileNotFoundError:
        print("Error: the specified file does not exist.")
    except OSError as error:
        print("File error:", error)


def q39():
    length = int(input("Enter password length (minimum 4): "))
    if length < 4:
        print("Password length must be at least 4.")
        return
    characters = string.ascii_letters + string.digits + string.punctuation
    # Ensure at least one lowercase, uppercase, digit and special character.
    password_chars = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation),
    ]
    password_chars += [random.choice(characters) for _ in range(length - 4)]
    random.shuffle(password_chars)
    print("Generated password:", "".join(password_chars))


def q40():
    date1 = datetime.strptime(input("Enter first date (DD-MM-YYYY): "), "%d-%m-%Y").date()
    date2 = datetime.strptime(input("Enter second date (DD-MM-YYYY): "), "%d-%m-%Y").date()
    print("Number of days between dates:", abs((date2 - date1).days))


QUESTIONS = {
    1: q1, 2: q2, 3: q3, 4: q4, 5: q5, 6: q6, 7: q7, 8: q8, 9: q9, 10: q10,
    11: q11, 12: q12, 13: q13, 14: q14, 15: q15, 16: q16, 17: q17, 18: q18,
    19: q19, 20: q20, 21: q21, 22: q22, 23: q23, 24: q24, 25: q25, 26: q26,
    27: q27, 28: q28, 29: q29, 30: q30, 31: q31, 32: q32, 33: q33, 34: q34,
    35: q35, 36: q36, 37: q37, 38: q38, 39: q39, 40: q40,
}


def main():
    while True:
        choice = input("\nEnter question number (1-40) or 0 to exit: ")
        try:
            number = int(choice)
        except ValueError:
            print("Please enter a valid number.")
            continue
        if number == 0:
            print("Goodbye!")
            break
        if number not in QUESTIONS:
            print("Choose a number from 1 to 40.")
            continue
        try:
            QUESTIONS[number]()
        except ValueError:
            print("Invalid value. Please check your input and try again.")
        except ZeroDivisionError:
            print("Cannot divide by zero.")


if __name__ == "__main__":
    main()
