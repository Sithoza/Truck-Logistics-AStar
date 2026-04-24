import heapq
import time

# 1. Complete graph of Mahikeng local municipality
graph = {
    "Disaneng": ["Mahikeng", "Madibogo"],
    "Mahikeng": ["Disaneng", "Mmabatho", "Slurry", "Bakerville", "Madibogo"],
    "Madibogo": ["Disaneng", "Mahikeng", "Sannieshof"],
    "Mmabatho": ["Mahikeng", "Slurry"],
    "Slurry": ["Mahikeng", "Mmabatho", "Zeerust", "Groot Marico", "Bakerville"],
    "Bakerville": ["Mahikeng", "Slurry", "Lichtenburg"],
    "Zeerust": ["Slurry", "Groot Marico"],
    "Groot Marico": ["Slurry", "Zeerust"],
    "Lichtenburg": ["Bakerville", "Coligny"],
    "Coligny": ["Lichtenburg", "Ottosdal"],
    "Ottosdal": ["Coligny", "Sannieshof"],
    "Sannieshof": ["Ottosdal", "Delareyville", "Madibogo"],
    "Delareyville": ["Sannieshof"]
}

# 2. Distance between areas (km)
weights = {
    ("Disaneng", "Mahikeng"): 25,
    ("Disaneng", "Madibogo"): 35,
    ("Mahikeng", "Mmabatho"): 10,
    ("Mahikeng", "Slurry"): 20,
    ("Mahikeng", "Bakerville"): 35,
    ("Mahikeng", "Madibogo"): 30,
    ("Mmabatho", "Slurry"): 15,
    ("Slurry", "Zeerust"): 35,
    ("Slurry", "Groot Marico"): 40,
    ("Slurry", "Bakerville"): 25,
    ("Zeerust", "Groot Marico"): 20,
    ("Bakerville", "Lichtenburg"): 20,
    ("Lichtenburg", "Coligny"): 30,
    ("Coligny", "Ottosdal"): 35,
    ("Ottosdal", "Sannieshof"): 25,
    ("Sannieshof", "Delareyville"): 30,
    ("Madibogo", "Sannieshof"): 35
}

# 3. Heuristic to goal = Coligny (traffic per city from the table)
heuristic = {
    "Disaneng": 70,
    "Mahikeng": 50,
    "Mmabatho": 55,
    "Slurry": 45,
    "Zeerust": 65,
    "Groot Marico": 75,
    "Bakerville": 30,
    "Lichtenburg": 20,
    "Coligny": 0,
    "Ottosdal": 25,
    "Sannieshof": 40,
    "Delareyville": 55,
    "Madibogo": 60
}

# 4. Undirected edge cost
def get_cost(a, b, weights):
    if (a, b) in weights:
        return weights[(a, b)]
    elif (b, a) in weights:
        return weights[(b, a)]
    else:
        raise ValueError(f"No weight found between '{a}' and '{b}'")

# 5. A* Search code
def astar(graph, weights, heuristic, start, goal):
    open_set = []
    heapq.heappush(open_set, (heuristic[start], start))

    came_from = {}
    g_score = {node: float("inf") for node in graph}
    g_score[start] = 0

    f_score = {node: float("inf") for node in graph}
    f_score[start] = heuristic[start]

    visited_order = []

    while open_set:
        _, current = heapq.heappop(open_set)

        if current not in visited_order:
            visited_order.append(current)

        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            return path, visited_order, g_score[goal]

        for neighbor in graph[current]:
            cost = get_cost(current, neighbor, weights)
            tentative_g = g_score[current] + cost

            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + heuristic[neighbor]
                heapq.heappush(open_set, (f_score[neighbor], neighbor))

    return None, visited_order, float("inf")

# 6. Simulation function
def simulate_path(path, visit_order, total_cost):
    print("\n" + "="*50)
    print("🚚 TRUCK LOGISTICS ROUTE OPTIMIZATION 🚚")
    print("="*50)
    print("\n📍 Starting delivery...\n")
    
    for i, node in enumerate(path):
        print(f"📍 Stop {i+1}: Truck is now at {node}")
        time.sleep(0.5)
    
    print("\n" + "="*50)
    print("✅ DESTINATION REACHED! ✅")
    print("="*50)
    print(f"\n📋 Visited Order: {' → '.join(visit_order)}")
    print(f"🛣️  Optimal Path: {' → '.join(path)}")
    print(f"💰 Total Cost: {total_cost} km")
    print("\n" + "="*50)

# 7. Run A* Search
start = "Disaneng"
goal = "Coligny"

print("\n🔍 Running A* Search Algorithm...")
print(f"Starting from: {start}")
print(f"Destination: {goal}")
print("-"*50)

path, visited_order, total_cost = astar(graph, weights, heuristic, start, goal)

# 8. Display results
if path:
    print(f"\n✅ Optimal route found!")
    simulate_path(path, visited_order, total_cost)
else:
    print(f"\n❌ No path found from {start} to {goal}")

# 9. Print summary for MCQ answers
print("\n📊 SUMMARY FOR MCQ ANSWERS:")
print(f"Optimal Path: {path}")
print(f"Total Cost: {total_cost} km")
print(f"Number of cities visited: {len(visited_order)}")
print(f"Number of cities in optimal path: {len(path)}")
