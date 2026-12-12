
pg = int(input("Enter number of passengers: "))
all_cost = 0

for i in range(1, pg + 1):
    total_cost = 0

    age = int(input("Enter age of passenger: "))
    cost = int(input("Enter cost of ticket: "))

    if age < 12:
        total_cost = (cost * 30) / 100
        total_cost = cost - total_cost

        print("Total cost of ticket for passenger", i, "is:", total_cost)
        all_cost += total_cost

    elif age > 59:
        total_cost = (cost * 50) / 100
        total_cost = cost - total_cost

        print("Total cost of ticket for passenger", i, "is:", total_cost)
        all_cost += total_cost

    else:
        print("Total cost of ticket for passenger", i, "is:", cost)
        all_cost += cost

print("Total passengers:", pg)
print("Total price after discount:", all_cost)
