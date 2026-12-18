"""
Name: Anjali Nandanwar
Roll Number: RU-25-10205
Unit: 2
Question Number: 2.2
"""

TOTAL_OPERATIONS = 0


def record_op(func):
    def wrapper(*args, **kwargs):
        global TOTAL_OPERATIONS
        TOTAL_OPERATIONS += 1
        return func(*args, **kwargs)
    return wrapper


def fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n: int) -> int:
    return 1 if n <= 1 else n * factorial(n - 1)


def recursive_sum(arr: list[int]) -> int:
    if not arr:
        return 0
    return arr[0] + recursive_sum(arr[1:])


def binary_search(arr: list[int], target: int, low: int = 0, high: int | None = None) -> int:
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)


@record_op
def apply_discount(values: list[float], discount_pct: float = 10.0, scale: float = 1.0) -> list[float]:
    cleaned = list(filter(lambda x: x >= 0, values))
    discounted = list(map(lambda x: round(x * (1 - discount_pct / 100) * scale, 2), cleaned))
    return discounted


def main() -> None:
    while True:
        print("\n=== Functional Data Pipeline & Recursive Toolkit ===")
        print("1. Recursive Suite (Fib, Fact, Sum, Binary Search)")
        print("2. Pipeline (Filter Negatives, Evens, Discount & Squares)")
        print("3. Show Total Operations")
        print("0. Exit")

        choice = input("Choice: ").strip()
        if choice == "0":
            break
        if choice == "1":
            global TOTAL_OPERATIONS
            TOTAL_OPERATIONS += 1
            nums = [12, 4, 19, 7, 25, 3]
            sorted_nums = sorted(nums)
            print(f"Fib(7)={fibonacci(7)}, Fact(5)={factorial(5)}, Sum={recursive_sum(nums)}")
            print(f"Binary Search 19 in {sorted_nums} -> index {binary_search(sorted_nums, 19)}")
        elif choice == "2":
            raw = input("Enter numbers (comma-separated): ")
            data = [float(x.strip()) for x in raw.split(",") if x.strip()]
            evens = list(filter(lambda x: x % 2 == 0, data))
            squares = list(map(lambda x: x ** 2, data))
            discounted = apply_discount(data, discount_pct=15.0)
            print(f"Evens: {evens} | Squares: {squares} | Discounted (>=0): {discounted}")
        elif choice == "3":
            print(f"Total operations executed: {TOTAL_OPERATIONS}")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()