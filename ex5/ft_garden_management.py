class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class Plant:
    def __init__(self, plant_name: str, water_level: int,
                 sunlight_hours: int) -> None:
        self.plant_name = plant_name
        self.water_level = water_level
        self.sunlight_hours = sunlight_hours


class GardenManager:
    def __init__(self):
        self.plants = []
        self.tank = 100

    def add_plants(self, plant: Plant) -> None:
        try:
            if not plant.plant_name:
                raise PlantError("Plant name cannot be empty!")
            self.plants += [plant]
            print(f"Added {plant.plant_name} successfully")
        except PlantError as e:
            print(f"Error adding plant: {e}")

    def water_plants(self) -> None:
        print("Opening watering system")
        try:
            for plant in self.plants:
                if self.tank <= 0:
                    raise WaterError("Not enough water in tank")
                plant.water_level += 1
                self.tank -= 10
                print(f"Watering {plant.plant_name}- success")
        except WaterError as e:
            print(f"Error: {e}")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self) -> None:
        for p in self.plants:
            try:
                if p.water_level < 1:
                    raise WaterError(f"Water level {p.water_level} "
                                     f"is too low (min 1)")
                if p.water_level > 10:
                    raise WaterError(f"Water level {p.water_level} "
                                     f"is too high (max 10)")
                if p.sunlight_hours < 2:
                    raise PlantError(f"Sunlight hours {p.sunlight_hours} "
                                     f"is too low (min 2)")
                if p.sunlight_hours > 12:
                    raise PlantError(f"Sunlight hours {p.sunlight_hours} "
                                     f"is too high (max 12)")
                print(f"{p.plant_name}: healthy (water: {p.water_level}, "
                      f"sun: {p.sunlight_hours})")
            except GardenError as e:
                print(f"Error checking {p.plant_name}: {e}")

    def check_error_recovery(self) -> None:
        if self.tank <= 0:
            raise WaterError("Not enough water in tank")


def test_garden_management():
    print("=== Garden Management System ===\n")

    manager = GardenManager()

    plants_to_add = [
        Plant("tomato", 4, 8),
        Plant("lettuce", 3, 6),
        Plant("", 5, 8),
    ]
    print("Adding plants to garden...")
    for plant in plants_to_add:
        manager.add_plants(plant)
    print()

    print("Watering plants...")
    manager.water_plants()
    print()

    print("Checking plant health...")
    manager.plants[1].water_level = 15
    manager.check_plant_health()
    print()

    print("Testing error recovery...")
    try:
        manager.tank = 0
        manager.check_error_recovery()
    except GardenError as e:
        print(f"Caught GardenError: {e}")
    finally:
        print("System recovered and continuing...\n")

    print("Garden management system test complete!")


if __name__ == "__main__":
    try:
        test_garden_management()
    except Exception as e:
        print(e)
