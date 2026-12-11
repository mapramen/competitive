import sys
from collections import deque
import heapq

def get_hash(positions: list[tuple[int, int]]) -> int:
	return hash(tuple(sorted(positions)))

def solve(s: list[str]) -> int:
	n, m = len(s), len(s[0])

	d: list[list[int]] = [[-1] * m for _ in range(n)]
	bfs: deque[tuple[int, int]] = deque()

	for x in range(n):
		for y in range(m):
			if s[x][y] == 'S':
				d[x][y] = 0
				bfs.append((x, y))

	while bfs:
		x, y = bfs.popleft()
		if s[x][y] == '@':
			continue
		for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
			nx, ny = x + dx, y + dy
			if 0 <= nx < n and 0 <= ny < m and s[nx][ny] != '#' and d[nx][ny] == -1:
				d[nx][ny] = d[x][y] + 1
				bfs.append((nx, ny))

	Q: list[tuple[int, int, list[tuple[int, int]]]] = []

	heapq.heappush(Q, (0, 0, list((x, y) for x in range(n) for y in range(m) if s[x][y] == '@')))
	S: set[int] = set()
	S.add(get_hash(Q[0][2]))

	position_set: set[tuple[int, int]] = set()

	print(*s, sep="\n")

	while Q:
		_, steps, positions = heapq.heappop(Q)

		position_set.clear()
		position_set.update(positions)

		if len(position_set) != len(positions):
			continue

		if all(s[x][y] == 'S' for x, y in positions):
			print(steps)
			return steps

		for (dx, dy) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
			new_positions: list[tuple[int, int]] = []
			for x, y in positions:
				nx, ny = x + dx, y + dy
				if s[nx][ny] == '#':
					nx, ny = x, y
				new_positions.append((nx, ny))
			h = get_hash(new_positions)
			if h not in S:
				S.add(h)
				heapq.heappush(Q, (steps + max(d[x][y] for x, y in new_positions), steps + 1, new_positions))

	assert False, "No solution found"

if __name__ == "__main__":
	ans = 1

	s: list[str] = []
	for line in sys.stdin:
		row = line.strip()

		if not row:
			ans = ans * solve(s)
			s = []
		else:
			s.append(line.strip())
	
	if s:
		ans = ans * solve(s)

	print(ans)