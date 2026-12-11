import sys
from collections import deque

def solve(s: list[str]) -> int:
	n, m = len(s), len(s[0])

	d: list[list[int]] = [[-1] * m for _ in range(n)]
	Q: deque[tuple[int, int]] = deque()

	for x in range(n):
		for y in range(m):
			if s[x][y] == 'S':
				d[x][y] = 0
				Q.append((x, y))

	while Q:
		x, y = Q.popleft()
		if s[x][y] == '@':
			continue
		for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
			nx, ny = x + dx, y + dy
			if 0 <= nx < n and 0 <= ny < m and s[nx][ny] != '#' and d[nx][ny] == -1:
				d[nx][ny] = d[x][y] + 1
				Q.append((nx, ny))

	# print(*s, sep="\n")
	# print(*d, sep="\n")

	cnt = sum(1 for x in range(n) for y in range(m) if s[x][y] == '@')
	ans = sum(d[x][y] for x in range(n) for y in range(m) if s[x][y] == '@')
	print(cnt, ans)
	return ans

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