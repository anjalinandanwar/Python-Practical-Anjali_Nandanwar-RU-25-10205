"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 1
Question Number: 1.1
"""

import math


def prime_factors(n: int) -> list[int]:
    factors = []
    num = abs(n)
    while num % 2 == 0:
        factors.append(2)
        num //= 2
    divisor = 3
    while divisor * divisor <= num:
        while num % divisor == 0:
            factors.append(divisor)
            num //= divisor
        divisor += 2
    if num > 1:
        factors.append(num)
    return factors


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def is_armstrong(n: int) -> bool:
    if n < 0:
        return False
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n


def is_palindrome(n: int) -> bool:
    s = str(abs(n))
    return s == s[::-1]


def pyramid_pattern(rows: int) -> None:
    for i in range(1, rows + 1):
        spaces = " " * (rows - i)
        asc = "".join(str(x) for x in range(1, i + 1))
        desc = "".join(str(x) for x in range(i - 1, 0, -1))
        print(spaces + asc + desc)


def get_int(prompt: str) -> int | None:
    raw = input(prompt).strip()
    try:
        return int(raw)
    except ValueError:
        print("Invalid integer input.")
        return None


def main() -> None:
    while True:
        print("\n=== Number Theory & Pattern Suite ===")
        print("1. Prime Factors & Prime Check")
        print("2. Armstrong & Palindrome Check")
        print("3. GCD & LCM")
        print("4. Numeric Pyramid Pattern")
        print("5. Future Option (Placeholder)")
        print("0. Exit")

        choice = input("Enter choice: ").strip()
        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("Invalid choice. Try again.")
            continue

        if choice == "0":
            print("Exiting...")
            break
        if choice == "5":
            pass
            print("This feature is under development.")
            continue

        if choice == "1":
            n = get_int("Enter an integer: ")
            if n is None:
                continue
            print(f"Prime: {is_prime(n)} | Prime factors: {prime_factors(n)}")
        elif choice == "2":
            n = get_int("Enter an integer: ")
            if n is None:
                continue
            print(f"Armstrong: {is_armstrong(n)} | Palindrome: {is_palindrome(n)}")
        elif choice == "3":
            a = get_int("Enter first integer: ")
            b = get_int("Enter second integer: ")
            if a is None or b is None:
                continue
            gcd_val = math.gcd(a, b)
            lcm_val = 0 if (a == 0 or b == 0) else abs(a * b) // gcd_val
            print(f"GCD: {gcd_val} | LCM: {lcm_val}")
        elif choice == "4":
            rows = get_int("Enter number of rows (1-15): ")
            if rows is None or not (1 <= rows <= 15):
                print("Please enter rows between 1 and 15.")
                continue
            pyramid_pattern(rows)


if __name__ == "__main__":
    main()