import math
import sys

def add_edge(adj: dict[int, set[int]], u: int, v: int):
	if u not in adj:
		adj[u] = set()
	adj[u].add(v)

	if v not in adj:
		adj[v] = set()
	adj[v].add(u)

def get_middle(adj: dict[int, set[int]]) -> int:
	n = int(math.sqrt(len(adj)))
	assert n % 2 == 1
	start, _ = min(adj.items(), key=lambda item: len(item[1]))
	
	level_number = 1
	current_level: list[int] = [start]
	next_level: list[int] = []
	visited: set[int] = {start}

	while current_level:
		level_number += 1

		pos_in_level = 0
		for node in current_level:
			children = [v for v in adj[node] if v not in visited]
			children.sort(key=lambda x: len(adj[x]))

			for child in children:
				pos_in_level += 1
				if level_number == n and 2 * pos_in_level - 1 == n:
					return child
				next_level.append(child)
				visited.add(child)

		current_level = next_level
		next_level = []
	
	assert False, "Middle not found"

if __name__ == "__main__":
	adj: dict[int, set[int]] = {}

	for line in sys.stdin:
		u, vs = line.strip().split("-")
		u = int(u)
		for v in map(int, vs.split(",")):
			add_edge(adj, u, v)

	print(get_middle(adj))