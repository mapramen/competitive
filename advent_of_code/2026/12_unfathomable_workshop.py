from queue import PriorityQueue
import sys

def read_mode() -> list[str]:
	lines: list[str] = []

	while line := sys.stdin.readline():
		line = line.strip()
		if not line:
			if lines:
				break
			else:
				continue
		lines.append(line)

	return lines

def read_inputs() -> dict[str, dict[str, list[str]]]:
	modes: dict[str, dict[str, list[str]]] = {}

	while line := sys.stdin.readline():
		line = line.strip()
		if line.startswith("Room "):
			_, room, _ = line.split("\"")
			modes[room] = {}
			modes[room]["recursive"] = read_mode()
			modes[room]["mundane"] = read_mode()
		else:
			continue
	return modes

def is_on_border(n: int, m: int, x: int, y: int) -> bool:
	return x == 0 or x == n - 1 or y == 0 or y == m - 1

def update_dp(dp: dict[tuple[int, int], dict[tuple[int, int], int]], x1: int, y1: int, x2: int, y2: int, val: int) -> None:
	if (x1, y1) not in dp:
		dp[(x1, y1)] = {}

	if (x2, y2) not in dp:
		dp[(x2, y2)] = {}

	if (x2, y2) not in dp[(x1, y1)] or val < dp[(x1, y1)][(x2, y2)]:
		dp[(x1, y1)][(x2, y2)] = val
		dp[(x2, y2)][(x1, y1)] = val

def create_mundane_dp(s: list[str]) -> dict[tuple[int, int], dict[tuple[int, int], int]]:
	n, m = len(s), len(s[0])
	dp: dict[tuple[int, int], dict[tuple[int, int],int]] = {}

	for x in range(n):
		for y in range(m):
			if s[x][y] == '.':
				dp[(x, y)] = {}
				dp[(x, y)][(x, y)] = 0

	return dp

def combine(n: int, m: int,
	adj: dict[tuple[int, int], dict[tuple[int, int],int]]) -> dict[tuple[int, int], dict[tuple[int, int],int]]:
	dp: dict[tuple[int, int], dict[tuple[int, int],int]] = {}

	for (x1, y1), _ in adj.items():
		if not is_on_border(n, m, x1, y1):
			continue

		d: dict[tuple[int, int], int] = {}
		Q: PriorityQueue[tuple[int, int, int]] = PriorityQueue()

		Q.put((0, x1, y1))
		d[(x1, y1)] = 0

		while not Q.empty():
			dist, x, y = Q.get()

			if dist > d[(x, y)]:
				continue

			for (dx, dy) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
				nx, ny = x + dx, y + dy
				if (nx, ny) in adj and ((nx, ny) not in d or dist + 1 < d[(nx, ny)]):
					d[(nx, ny)] = dist + 1
					Q.put((d[(nx, ny)], nx, ny))

			for (nx, ny), val in adj[(x, y)].items():
				if (nx, ny) not in d or dist + val < d[(nx, ny)]:
					d[(nx, ny)] = dist + val
					Q.put((d[(nx, ny)], nx, ny))

		for (x2, y2), val in d.items():
			if (x2, y2) != (x1, y1) and is_on_border(n, m, x2, y2):
				update_dp(dp, x1, y1, x2, y2, val)

	return dp

def solve(
	dp: dict[tuple[int, str], tuple[int, int, dict[tuple[int, int], dict[tuple[int, int],int]]]],
	modes: dict[str, dict[str, list[str]]],
	level: int,
	room: str) -> tuple[int, int, dict[tuple[int, int], dict[tuple[int, int],int]]]:
	if (level, room) in dp:
		return dp[(level, room)]

	n, m = 0, 0
	room_layout = modes[room]["mundane"] if level == -1 else modes[room]["recursive"]
	dp_room: dict[tuple[int, int], dict[tuple[int, int],int]] = {}

	if level == -1:
		n, m = len(room_layout), len(room_layout[0])
		dp_room = create_mundane_dp(room_layout)
	else:
		for s in room_layout:
			m = 0
			for (col, c) in enumerate(s):
				n_cell, m_cell, dp_cell = solve(dp, modes, level - 1, c)

				for (x1, y1), dpxy in dp_cell.items():
					for (x2, y2), val in dpxy.items():
						update_dp(dp_room, x1 + n, y1 + m, x2 + n, y2 + m, val)

				m += m_cell
				if col == len(s) - 1:
					n += n_cell

	dp_room = combine(n, m, dp_room)
	dp[(level, room)] = (n, m, dp_room)
	print(f"Level {level}, Room {room}: n={n}, m={m}, dp_size={len(dp_room)}")
	return n, m, dp_room
		
if __name__ == "__main__":
	modes = read_inputs()

	dp: dict[tuple[int, str], tuple[int, int, dict[tuple[int, int], dict[tuple[int, int],int]]]] = {}
	n, m, dis = solve(dp, modes, 8, "T")

	ans: int | None = None
	for (x1, y1), dpxy in dis.items():
		for (x2, y2), val in dpxy.items():
			if y1 == 0 and y2 == m - 1 and (ans is None or val < ans):
				ans = val
	print(ans if ans != None else -1)