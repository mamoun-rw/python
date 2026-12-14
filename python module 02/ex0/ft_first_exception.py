def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")

    try:
        temp = "25"
        print(f"Input data is '{temp}'")
        num = input_temperature(temp)
        print("Temperature is now", num, "°C\n")
    except ValueError as error:
        print("Caught input_temperature error:", error)

    try:
        temp = "abc"
        print(f"Input data is '{temp}'")
        num = input_temperature(temp)
        print("Temperature is now", num, "°C")
    except ValueError as error:
        print("Caught input_temperature error:", error)
    finally:
        print("\nAll tests completed - program didn't crash!")