def check_temperature(temp_str: str) -> int:
    if not temp_str:
        raise ValueError("No Temperature Input Provided\n")

    try:
        temp_int = int(temp_str)
    except (ValueError):
        raise ValueError(f"'{temp_str}' is not a valid number")
    if temp_int > 40:
        raise ValueError(f"{temp_int}°C is too hot for plants (max 40°C)")
    elif temp_int < 0:
        raise ValueError(f"{temp_int}°C is too cold for plants (min 0°C)")

    print(f"Temperature {temp_int}°C is perfect for plants!\n")
    return temp_int


def test_temperature_input() -> None:
    print("=== Garden Temperature Checker ===\n")
    test_cases = ["25", "abc", "100", "-50"]

    for case in test_cases:
        print(f"Testing temperature: {case}")
        try:
            check_temperature(case)
        except ValueError as e:
            print(f"Error: {e}\n")
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    try:
        test_temperature_input()
    except Exception as e:
        print(f"Error: {e}")
