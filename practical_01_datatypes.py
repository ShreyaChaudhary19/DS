"""Practical 1: Python built-in data types and variables.

Demonstrates text, numeric, sequence, mapping and set data types,
type inspection, basic operations and user input.
"""


def main():
    # Variables and numeric types
    integer_value = 25
    float_value = 12.5
    complex_value = 2 + 3j

    # Text type
    text_value = "Data Science"

    # Sequence types
    list_value = [10, 20, 30, "Python"]
    tuple_value = (10, 20, 30)
    range_value = range(1, 6)

    # Mapping and set types
    dictionary_value = {"name": "Amit", "age": 20}
    set_value = {1, 2, 3, 3}
    frozen_set_value = frozenset({1, 2, 3})

    values = {
        "int": integer_value,
        "float": float_value,
        "complex": complex_value,
        "str": text_value,
        "list": list_value,
        "tuple": tuple_value,
        "range": range_value,
        "dict": dictionary_value,
        "set": set_value,
        "frozenset": frozen_set_value,
    }

    print("PYTHON BUILT-IN DATA TYPES")
    for label, value in values.items():
        print(f"{label}: {value!r} | type = {type(value).__name__}")

    print("\nBasic operations")
    print("Integer + float:", integer_value + float_value)
    print("Text in uppercase:", text_value.upper())
    print("First list item:", list_value[0])
    print("Dictionary name:", dictionary_value["name"])
    print("Range as list:", list(range_value))

    # Optional user input, with safe conversion
    user_text = input("\nEnter a value to inspect (or press Enter to skip): ").strip()
    if user_text:
        print("Input value:", user_text)
        print("Input type:", type(user_text).__name__)
        try:
            number = float(user_text)
            print("As a number:", number)
        except ValueError:
            print("The entered value is not numeric.")


if __name__ == "__main__":
    main()
