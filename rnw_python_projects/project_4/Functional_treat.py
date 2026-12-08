"""Data Analyzer and Transformer Program"""

# Global variables
data = []
summary = {"total": 0, "average": 0}


def check_data():
    """Check whether data is available."""
    if len(data) == 0:
        print("\nPlease enter data first.")
        return False
    return True


def get_flat_data():
    """Convert 2D list into 1D list for calculations."""
    if len(data) > 0 and isinstance(data[0], list):
        values = []
        for row in data:
            values.extend(row)
        return values
    return data


def show_grid(values):
    """Display a 2D list row by row."""
    for row in values:
        print(row)


def update_summary():
    """Update the global summary of the dataset."""
    global summary

    values = get_flat_data()

    if len(values) > 0:
        summary["total"] = len(values)
        summary["average"] = round(sum(values) / len(values), 2)
    else:
        summary["total"] = 0
        summary["average"] = 0


def input_data():
    """Take 1D data, 2D data or sample data from the user."""
    global data

    print("\n1. Enter 1D list")
    print("2. Enter 2D list")
    print("3. Use sample data")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            values = input("Enter numbers separated by spaces: ")
            data = [int(x) for x in values.split()]

        elif choice == "2":
            rows = int(input("Enter number of rows: "))
            data = []

            for i in range(rows):
                values = input("Enter values for row " + str(i + 1) + ": ")
                row = [int(x) for x in values.split()]
                data.append(row)

        elif choice == "3":
            data = [34, 12, 56, 78, 43, 21, 90]

        else:
            print("Invalid choice.")
            return

        if len(get_flat_data()) == 0:
            print("No data was entered.")
            data = []
            return

        update_summary()
        print("\nData saved successfully.")

        if isinstance(data[0], list):
            print("Your 2D data is:")
            show_grid(data)
        else:
            print("Your data:", data)

    except ValueError:
        print("Please enter numbers only.")
        data = []
        update_summary()


def show_values(*values):
    """Accept and display multiple values using args."""
    print("Values:", values)


def show_details(**details):
    """Display dataset details using kwargs."""
    for key, value in details.items():
        print(key, ":", value)


def average(values):
    """Calculate average using a user-defined function."""
    return sum(values) / len(values)


def find_duplicates(values):
    """Find duplicate values in the list."""
    duplicates = []

    for value in values:
        if values.count(value) > 1 and value not in duplicates:
            duplicates.append(value)

    return duplicates


def find_unique(values):
    """Find unique values in the list."""
    unique = []

    for value in values:
        if value not in unique:
            unique.append(value)

    return unique


def data_summary():
    """Show basic data details using built-in and user-defined functions."""
    if not check_data():
        return

    values = get_flat_data()

    print("\nData Summary:")
    print("Total elements:", len(values))
    print("Minimum value:", min(values))
    print("Maximum value:", max(values))
    print("Sum of values:", sum(values))
    print("Average value:", round(average(values), 2))
    print("Duplicate values:", find_duplicates(values))
    print("Unique values:", find_unique(values))

    print("\nExample of *args:")
    show_values(*values[:5])

    print("\nExample of **kwargs:")
    show_details(total=len(values), minimum=min(values),
                 maximum=max(values), average=round(average(values), 2))

    print("\nGlobal summary:", summary)


def factorial(number):
    """Calculate factorial using recursion."""
    if number == 0 or number == 1:
        return 1
    return number * factorial(number - 1)


def calculate_factorial():
    """Take a number and display its factorial."""
    try:
        number = int(input("\nEnter a number: "))

        if number < 0:
            print("Factorial is not possible for negative numbers.")
        else:
            print("Factorial of", number, "is:", factorial(number))

    except ValueError:
        print("Please enter a valid whole number.")


def filter_data():
    """Filter values using lambda and filter functions."""
    if not check_data():
        return

    values = get_flat_data()

    try:
        limit = int(input("\nEnter threshold value: "))
        print("1. Show values greater than or equal to threshold")
        print("2. Show values below threshold")
        choice = input("Enter your choice: ")

        if choice == "2":
            result = list(filter(lambda x: x < limit, values))
        else:
            result = list(filter(lambda x: x >= limit, values))

        print("Filtered data:", result)

        doubled = list(map(lambda x: x * 2, result))
        print("Values after multiplying by 2:", doubled)

    except ValueError:
        print("Please enter a valid number.")


def sort_data():
    """Sort 1D data using sort and 2D rows using sorted."""
    if not check_data():
        return

    print("\n1. Ascending order")
    print("2. Descending order")
    choice = input("Enter your choice: ")

    reverse = choice == "2"

    if isinstance(data[0], list):
        new_data = sorted(data, key=lambda row: sum(row), reverse=reverse)

        print("\nOriginal 2D list:")
        show_grid(data)

        print("\nSorted rows (based on row total):")
        show_grid(new_data)

    else:
        data.sort(reverse=reverse)
        print("\nSorted data:", data)

    update_summary()


def get_statistics(values):
    """Return minimum, maximum, sum and average."""
    small = min(values)
    big = max(values)
    total = sum(values)
    avg = round(average(values), 2)

    return small, big, total, avg


def show_statistics():
    """Display statistics returned by a function."""
    if not check_data():
        return

    values = get_flat_data()
    small, big, total, avg = get_statistics(values)

    print("\nDataset Statistics:")
    print("Minimum value:", small)
    print("Maximum value:", big)
    print("Sum of values:", total)
    print("Average value:", avg)


def main():
    """Display the menu and run the selected option."""
    menu = {
        "1": ("Input Data", input_data),
        "2": ("Display Data Summary", data_summary),
        "3": ("Calculate Factorial", calculate_factorial),
        "4": ("Filter Data by Threshold", filter_data),
        "5": ("Sort Data", sort_data),
        "6": ("Display Dataset Statistics", show_statistics)
    }

    print("Welcome to the Data Analyzer and Transformer Program")

    while True:
        print("\nMain Menu:")

        for key, item in menu.items():
            print(key + ".", item[0])
            print("   ", item[1].__doc__)

        print("7. Exit Program")

        choice = input("Please enter your choice: ")

        if choice == "7":
            print("\nThank you for using the Data Analyzer and Transformer Program. Goodbye!")
            break

        elif choice in menu:
            menu[choice][1]()

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
