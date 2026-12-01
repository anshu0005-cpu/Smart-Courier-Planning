import time
import random
import io
from contextlib import redirect_stdout

# ==========================================
# INTELLIGENT COURIER PLANNING SYSTEM
# ==========================================

parcels = [
    {"id": 101, "name": "Parcel A", "weight": 2, "priority": 9, "deadline": 2, "destination": "B"},
    {"id": 102, "name": "Parcel B", "weight": 5, "priority": 7, "deadline": 4, "destination": "C"},
    {"id": 103, "name": "Parcel C", "weight": 3, "priority": 10, "deadline": 1, "destination": "D"},
    {"id": 104, "name": "Parcel D", "weight": 4, "priority": 6, "deadline": 3, "destination": "E"},
    {"id": 105, "name": "Parcel E", "weight": 1, "priority": 8, "deadline": 2, "destination": "F"},
]

graph = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "C": 1, "D": 5},
    "C": {"A": 2, "B": 1, "D": 8, "E": 10},
    "D": {"B": 5, "C": 8, "E": 2, "F": 6},
    "E": {"C": 10, "D": 2, "F": 3},
    "F": {"D": 6, "E": 3},
}

vehicle_capacity = 10
depot = "A"


# ==========================================
# DISPLAY PARCELS
# ==========================================

def display_parcels():
   
    print("\n--- Available Parcels ---")
    for parcel in parcels:
        print(
            f"ID: {parcel['id']} | {parcel['name']} | "
            f"Weight: {parcel['weight']} kg | "
            f"Priority: {parcel['priority']} | "
            f"Deadline: {parcel['deadline']} | "
            f"Destination: {parcel['destination']}"
        )


# ==========================================
# PRIORITY SORTING
# ==========================================


def sort_parcels():
    sorted_parcels = sorted(
        parcels,
        key=lambda parcel: (
            parcel["deadline"],
            -parcel["priority"]
        )
    )

    print("\n--- Parcels Sorted by Deadline and Priority ---")
    for parcel in sorted_parcels:
        print(
            f"{parcel['name']} | "
            f"Deadline: {parcel['deadline']} | "
            f"Priority: {parcel['priority']} | "
            f"Weight: {parcel['weight']} kg"
        )

    return sorted_parcels



# ==========================================
# KNAPSACK DYNAMIC PROGRAMMING
# ==========================================

def knapsack_selection():
    print("\n--- Optimal Parcel Selection (Knapsack DP) ---")

    capacity = vehicle_capacity
    n = len(parcels)

    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight = parcels[i - 1]["weight"]
        priority = parcels[i - 1]["priority"]

        for w in range(capacity + 1):
            if weight <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    priority + dp[i - 1][w - weight]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    selected = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            w -= parcel["weight"]

    selected.reverse()

    total_weight = 0
    total_priority = 0

    print(f"Vehicle Capacity: {capacity} kg")
    print("Selected Parcels:")

    for parcel in selected:
        print(
            f"{parcel['name']} | Weight: {parcel['weight']} kg | "
            f"Priority: {parcel['priority']}"
        )
        total_weight += parcel["weight"]
        total_priority += parcel["priority"]

    print("Total Weight:", total_weight, "kg")
    print("Total Priority:", total_priority)

    return selected


# ==========================================
# DIJKSTRA SHORTEST PATH ALGORITHM
# ==========================================

def dijkstra(start):
    distances = {node: float("inf") for node in graph}
    distances[start] = 0

    visited = set()
    previous = {}

    while len(visited) < len(graph):
        current = min(
            (node for node in graph if node not in visited),
            key=lambda node: distances[node]
        )

        if distances[current] == float("inf"):
            break

        visited.add(current)

        for neighbor, distance in graph[current].items():
            new_distance = distances[current] + distance

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current

    return distances, previous


def show_shortest_paths():
    print("\n--- Shortest Distance from Depot ---")

    distances, previous = dijkstra(depot)

    for location in graph:
        print(f"Depot to {location}: {distances[location]} km")


# ==========================================
# NEAREST NEIGHBOR DELIVERY ROUTE
# ==========================================

def nearest_neighbor_route():
    print("\n--- Delivery Route (Nearest Neighbor) ---")

    current = depot
    unvisited = set(graph.keys())
    unvisited.remove(depot)

    route = [depot]
    total_distance = 0

    while unvisited:
        distances, previous = dijkstra(current)

        next_location = min(
            unvisited,
            key=lambda node: distances[node]
        )

        total_distance += distances[next_location]
        route.append(next_location)
        unvisited.remove(next_location)
        current = next_location

    distances, previous = dijkstra(current)
    total_distance += distances[depot]
    route.append(depot)

    print("Route:", " -> ".join(route))
    print("Total Route Distance:", total_distance, "km")

    return route


# ==========================================
# PERFORMANCE TESTING
# ==========================================

def performance_testing():
    print("\n--- Performance Testing ---")

    sizes = [100, 500, 1000]

    print("\n--- Sorting Comparison ---")

    for size in sizes:
        data = [random.randint(1, 10000) for _ in range(size)]

        # Built-in sorting
        start = time.perf_counter()
        sorted(data, reverse=True)
        builtin_time = time.perf_counter() - start

        # Bubble Sort
        bubble_data = data.copy()
        start = time.perf_counter()

        n = len(bubble_data)

        for i in range(n):
            for j in range(n - i - 1):
                if bubble_data[j] < bubble_data[j + 1]:
                    bubble_data[j], bubble_data[j + 1] = (
                        bubble_data[j + 1], bubble_data[j]
                    )

        bubble_time = time.perf_counter() - start

        print(f"\nDataset Size: {size}")
        print(f"Built-in Sort: {builtin_time:.6f} seconds")
        print(f"Bubble Sort: {bubble_time:.6f} seconds")

    # Benchmark existing project algorithms
    print("\n--- Algorithm Runtime Comparison ---")

    tests = [
        ("Knapsack DP", knapsack_selection),
        ("Dijkstra Shortest Path", lambda: dijkstra(depot)),
        ("Nearest Neighbor Route", nearest_neighbor_route)
    ]

    for name, algorithm in tests:
        start = time.perf_counter()

        # Suppress algorithm output during timing
        with redirect_stdout(io.StringIO()):
            algorithm()

        elapsed = time.perf_counter() - start

        print(f"{name}: {elapsed:.6f} seconds")

    print("\nPerformance testing completed.")

# ==========================================
# MAIN MENU
# ==========================================

def main():
    while True:
        print("\n" + "=" * 45)
        print(" INTELLIGENT COURIER PLANNING SYSTEM")
        print("=" * 45)

        print("1. Display Available Parcels")
        print("2. Sort Parcels by Priority")
        print("3. Optimal Parcel Selection (Knapsack)")
        print("4. Show Shortest Paths")
        print("5. Show Delivery Route")
        
        print("6. Exit")
        print("7. Performance Testing")
        
        

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
           display_parcels()

        elif choice == "2":
            sort_parcels()

        elif choice == "3":
            knapsack_selection()

        elif choice == "4":
            show_shortest_paths()

        elif choice == "5":
            nearest_neighbor_route()

        elif choice == "6":
            print("Thank you for using Courier Planning System!")
            break

        elif choice == "7":
            performance_testing()

        else:
            print("Invalid choice! Please enter 1 to 7.")


if __name__ == "__main__":
    main()
