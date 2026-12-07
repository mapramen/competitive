import math
import numpy as np
import sys

def add_edge(adj: dict[int, set[int]], u: int, v: int):
	if u not in adj:
		adj[u] = set()
	adj[u].add(v)

	if v not in adj:
		adj[v] = set()
	adj[v].add(u)

def get_id(original_coordinates: dict[int, tuple[int, int]], adj: dict[int, set[int]], target: int) -> int:
	assert len(original_coordinates) >= 3
	while len(original_coordinates) > 3:
		original_coordinates.popitem()

	n = int(math.sqrt(len(adj)))
	assert n % 2 == 1
	start, _ = min(adj.items(), key=lambda item: len(item[1]))

	grid_coordinates: dict[int, tuple[int, int]] = {}
	Q: list[tuple[int, int]] = [(start, 0)]
	visited: set[int] = {start}

	last_level_number, x, y = -1, 0, 0
	while Q:
		node, level_number = Q.pop(0)
		if level_number == last_level_number:
			x += 1
			y -= 1
		else:
			last_level_number = level_number
			x, y = 0, level_number

			while y >= n:
				x += 1
				y -= 1

		if node in original_coordinates or node == target:
			grid_coordinates[node] = (x, y)
		children = [v for v in adj[node] if v not in visited]
		children.sort(key=lambda v: len(adj[v]))
		for child in children:
			visited.add(child)
			Q.append((child, level_number + 1))

	X = np.ones((3, 3), dtype=float)
	b = np.zeros((2, 3), dtype=float)
	for i, key in enumerate(original_coordinates.keys()):
		X[0][i], X[1][i] = grid_coordinates[key]
		b[0][i], b[1][i] = original_coordinates[key]

	A = b.dot(np.linalg.inv(X))

	return A.dot(np.array([grid_coordinates[target][0], grid_coordinates[target][1], 1.0]))

if __name__ == "__main__":
	original_coordinates: dict[int, tuple[int, int]] = {}
	adj: dict[int, set[int]] = {}

	for i in range(1, 4):
		line = sys.stdin.readline()
		x, y = map(int, line.strip().split(","))
		original_coordinates[i] = (x, y)

	for line in sys.stdin:
		u, vs = line.strip().split("-")
		u = int(u)
		for v in map(int, vs.split(",")):
			add_edge(adj, u, v)

	print(get_id(original_coordinates, adj, 2026))