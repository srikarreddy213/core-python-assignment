def calculate_fare(distance):
    base = 50
    per_km = 10
    fare = base + (distance * per_km)
    return fare

trips = [5, 10, 3]

total_fare = 0
count = 1

for d in trips:
    fare = calculate_fare(d)
    print("Trip", count, ":", "$" + str(fare))
    total_fare = total_fare + fare
    count = count + 1

print("Total Fare:", "$" + str(total_fare))
