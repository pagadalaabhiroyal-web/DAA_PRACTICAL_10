
# Kruskal's Algorithm in Python

V = 5

# Edges: (weight, source, destination)
edges = [
    (2, 0, 1),
    (3, 1, 2),
    (6, 0, 3),
    (8, 1, 3),
    (5, 1, 4),
    (7, 2, 4),
    (9, 3, 4)
]

# Sort edges by weight
edges.sort()

parent = list(range(V))

# Find function
def find(i):
    if parent[i] != i:
        parent[i] = find(parent[i])
    return parent[i]

# Union function
def union(x, y):
    parent[find(x)] = find(y)

mst_cost = 0

print("Edge : Weight")

for weight, u, v in edges:

    x = find(u)
    y = find(v)

    # Check for cycle
    if x != y:
        print(f"{u} - {v} : {weight}")
        mst_cost += weight
        union(x, y)

print("Minimum Cost:", mst_cost)
