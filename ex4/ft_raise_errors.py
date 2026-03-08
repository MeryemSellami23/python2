class PlantError(Exception):
    pass


def check_plant_health(plant_name: str, water_level: int,
                       sunlight_hours: int) -> str:
    if not plant_name:
        raise PlantError("Plant name cannot be empty!")

    if water_level < 1:
        raise PlantError(f" Water level {water_level} is to low (min 1)")
    elif water_level > 10:
        raise PlantError(f" Water level {water_level} is to high (max 10)")

    if sunlight_hours < 2:
        raise PlantError(f"Sunlight hours {sunlight_hours} is too low (min 2)")
    elif sunlight_hours > 12:
        raise PlantError(f"Sunlight hours {sunlight_hours}"
                         f"is too high (max 12)")
    return f"Plant '{plant_name}' is healthy!"


def test_plant_checks() -> None:
    print("=== Garden Plant Health Checker ===\n")
    print("Testing good values...")
    try:
        result = check_plant_health("tomato", 3, 7)
        print(result)
    except PlantError as e:
        print(e)
    print("\nTesting empty plant name...")
    try:
        check_plant_health("", 3, 7)
    except PlantError as e:
        print(f"Error: {e}")
    print("\nTesting bad water level...")
    try:
        check_plant_health("Tomato", 15, 6)
    except PlantError as e:
        print(f"Error :{e}")
    print("\nTesting bad sunlight hours...")
    try:
        check_plant_health("Sunlight", 9, 0)
    except PlantError as e:
        print(f"Error : {e}")

    print("\nAll error raising tests completed!")


if __name__ == "__main__":
    try:
        test_plant_checks()
    except Exception as e:
        print(e)
