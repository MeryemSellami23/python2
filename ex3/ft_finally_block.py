def water_plants(plant_list: list) -> None:
    print("Opening watering system")
    try:
        for plant in plant_list:
            if not plant:
                raise ValueError("Cannot water None - invalid plant!")
            print(f"Watering {plant}")
    except ValueError as e:
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")
    good_plants = ["tomato", "lettuce", "carrots"]
    bad_plants = ["tomato", None, "carrots"]
    try:
        print("Testing normal watering...")
        water_plants(good_plants)
        print("Watering completed successfully!\n")
    except ValueError as e:
        print(f"Error: {e}")
    try:
        print("Testing with error...")
        water_plants(bad_plants)
    except ValueError as e:
        print(f"Error: {e}")
    finally:
        print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    try:
        test_watering_system()
    except Exception as e:
        print(e)
