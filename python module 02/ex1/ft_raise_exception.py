def input_temperature(temp_str: str) -> int:
    num = int(temp_str)
        
    if num < 0:
        raise ValueError(f"{num}°C is too cold for plants (min 0°C)")
    if num > 40:
        raise ValueError(f"{num}°C is too hot for plants (max 40°C)")
    return num 


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")

    try:
        temp = "25"
        
        print(f"Input data is '{temp}'")
        num = input_temperature(temp)
        print("Temperature is now", num, "°C\n")
    except ValueError as error:
        print("Caught input_temperature error:", error,"\n")

    try:
        temp = "abc"
        print(f"Input data is '{temp}'")
        num = input_temperature(temp)
        print("Temperature is now", num, "°C")
    except ValueError as error:
        print("Caught input_temperature error:", error,"\n")
    
    
    try:
        temp = "100"
        
        print(f"Input data is '{temp}'")
        num = input_temperature(temp)
        print("Temperature is now", num, "°C\n")
    except ValueError as error:
        print("Caught input_temperature error:", error,"\n")

    try:
        temp = "-50"
        
        print(f"Input data is '{temp}'")
        num = input_temperature(temp)
        print("Temperature is now", num, "°C\n")
    except ValueError as error:
        print("Caught input_temperature error:", error,"\n")

    finally:
        print("All tests completed - program didn't crash!")

def main():
    test_temperature()

if __name__=="__main__":
    main()
    