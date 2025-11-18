route = ["MRT", "Bus", "Jeepney"]

match route:
    case ["Bus", "MRT", "Jeepney"]:
        print("Standard route involving major public transport.")
        print(route)
    case ["Jeepney", "Tricycle"]:
        print("Shorter, local transport route.")
    case ["MRT", "Bus", ]:
        print("Common route using main thoroughfares.")
    case _: # Any
        print("Unknown or less common route.")