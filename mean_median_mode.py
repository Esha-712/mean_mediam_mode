"""
Mean, Median and Mode Calculator
A beginner-friendly Python project for ungrouped numerical data.
"""

from collections import Counter


def calculate_mean(numbers):
    """Return the arithmetic mean."""
    return sum(numbers) / len(numbers)


def calculate_median(numbers):
    """Return the middle value (or average of two middle values)."""
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    middle = n // 2

    if n % 2 == 1:
        return sorted_numbers[middle]

    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2


def calculate_mode(numbers):
    """
    Return the most frequent value(s).
    If every value occurs equally often, report that there is no mode.
    """
    counts = Counter(numbers)
    highest_frequency = max(counts.values())

    if highest_frequency == 1:
        return []

    return sorted(
        number for number, frequency in counts.items()
        if frequency == highest_frequency
    )


def get_numbers():
    """Ask the user for comma-separated numbers and validate the input."""
    while True:
        user_input = input(
            "Enter numbers separated by commas (example: 2, 4, 4, 6): "
        )

        try:
            numbers = [float(item.strip()) for item in user_input.split(",")]

            if not numbers or any(item.strip() == "" for item in user_input.split(",")):
                raise ValueError

            return numbers

        except ValueError:
            print("Invalid input. Please enter numbers separated by commas.")


def display_results(numbers):
    """Calculate and display mean, median, and mode."""
    mean = calculate_mean(numbers)
    median = calculate_median(numbers)
    modes = calculate_mode(numbers)

    print("\n--- Results ---")
    print(f"Data: {numbers}")
    print(f"Mean: {mean:g}")
    print(f"Median: {median:g}")

    if modes:
        formatted_modes = ", ".join(f"{value:g}" for value in modes)
        print(f"Mode: {formatted_modes}")
    else:
        print("Mode: No mode (all values occur equally often).")


def main():
    print("====================================")
    print("  MEAN, MEDIAN AND MODE CALCULATOR")
    print("====================================")

    numbers = get_numbers()
    display_results(numbers)

    print("\nThank you for using the calculator!")


if __name__ == "__main__":
    main()
