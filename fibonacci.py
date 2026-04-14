def fibonacci_iterative(n: int) -> list[int]:
    """
    Calculate the Fibonacci sequence up to n terms using an iterative approach.

    Args:
        n: The number of terms to generate.

    Returns:
        A list containing the Fibonacci sequence up to n terms.
    """
    if n <= 0:
        return []
    if n == 1:
        return [0]

    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence


def fibonacci_recursive(n: int) -> list[int]:
    """
    Calculate the Fibonacci sequence up to n terms using a recursive approach.

    Args:
        n: The number of terms to generate.

    Returns:
        A list containing the Fibonacci sequence up to n terms.
    """
    def fib(k: int) -> int:
        if k <= 0:
            return 0
        if k == 1:
            return 1
        return fib(k - 1) + fib(k - 2)

    return [fib(i) for i in range(n)]


def fibonacci_generator(n: int):
    """
    A generator that yields Fibonacci numbers up to n terms.

    Args:
        n: The number of terms to generate.

    Yields:
        The next Fibonacci number in the sequence.
    """
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def get_valid_input() -> int:
    """Prompt the user for a valid positive integer."""
    while True:
        try:
            n = int(input("Enter the number of terms (n > 0): "))
            if n <= 0:
                print("❌ Please enter a positive integer greater than 0.")
            else:
                return n
        except ValueError:
            print("❌ Invalid input. Please enter a whole number.")


def display_sequence(sequence: list[int], method: str) -> None:
    """Pretty-print the Fibonacci sequence."""
    print(f"\n{'─' * 45}")
    print(f"  Method : {method}")
    print(f"  Terms  : {len(sequence)}")
    print(f"  Result : {' → '.join(map(str, sequence))}")
    print(f"{'─' * 45}")


def main():
    print("╔══════════════════════════════════════════╗")
    print("║       Fibonacci Sequence Calculator      ║")
    print("╚══════════════════════════════════════════╝")

    n = get_valid_input()

    # --- Iterative ---
    iterative_result = fibonacci_iterative(n)
    display_sequence(iterative_result, "Iterative")

    # --- Recursive (capped to avoid long wait times) ---
    recursive_result = fibonacci_recursive(min(n, 30))
    label = "Recursive"
    if n > 30:
        label += " (capped at 30 terms to avoid slowdown)"
    display_sequence(recursive_result, label)

    # --- Generator ---
    generator_result = list(fibonacci_generator(n))
    display_sequence(generator_result, "Generator")

    # --- Bonus: print a single nth term ---
    print(f"\n  🔢 The {n}{'th' if 11 <= n % 100 <= 13 else {1:'st',2:'nd',3:'rd'}.get(n%10,'th')} Fibonacci number is: {iterative_result[-1]}")


if __name__ == "__main__":
    main()
