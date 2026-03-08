class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def check_wilting(value: int) -> bool:
    return value < 0


def check_water(level: int) -> bool:
    return level <= 0


def plant_health(wilting: int, name: str) -> None:
    if check_wilting(wilting):
        raise PlantError(f"The {name} plant is wilting!")
    else:
        print(f"The {name} plant is in good health")


def level_water(validation: int, name: str) -> None:
    if check_water(validation):
        raise WaterError(f"Not enough water in the {name}!")
    else:
        print(f"There is enough water in the {name}!")


if __name__ == "__main__":
    try:
        val = -3
        level = -4
        name_plant = "tomato"
        storage = "tank"

        print("=== Custom Garden Errors Demo ===")
        print("\nTesting PlantError...")
        try:
            plant_health(val, name_plant)
        except PlantError as e:
            print(f"Caught PlantError: {e}")

        print("\nTesting WaterError...")
        try:
            level_water(level, storage)
        except WaterError as e:
            print(f"Caught WaterError: {e}")

        print("\nTesting catching all garden errors...")

        try:
            plant_health(val, name_plant)
        except GardenError as e:
            print(f"Caught a garden error: {e}")

        try:
            level_water(level, storage)
        except GardenError as e:
            print(f"Caught a garden error: {e}")

        print("\nAll custom error types work correctly!")
    except Exception as e:
        print(e)
