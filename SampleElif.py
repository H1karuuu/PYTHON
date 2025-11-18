# Example 1: Determining transportation based on distance in Makati
distance_km = 10

if distance_km < 1:
    print("Consider walking.")
elif distance_km < 5:
    print("A jeepney or tricycle might be suitable.")
elif distance_km < 10:
    print("Consider taking the MRT or a bus.")
elif distance_km < 15:
    print("malayo yan man")
else:
    print("A longer commute might be necessary.")

# Example 2: Checking the time of day in Makati
hour = 14  # 2 PM

if hour < 12:
    print("Good morning!")
elif hour < 18:
    print("Good afternoon!")
else:
    print("Good evening!")


