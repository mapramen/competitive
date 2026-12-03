import sys

if __name__ == "__main__":
	s = [line.strip() for line in sys.stdin]

	n, m = len(s), len(s[0])
	points = [(x, y) for x in range(len(s)) for y in range(len(s[0])) if s[x][y] == '#']

	ans = 0
	for i in range(len(points)):
		x1, y1 = points[i]
		for j in range(i + 1, len(points)):
			x2, y2 = points[j]
			if (x1 + y1 + x2 + y2) % 2 != 0:
				continue

			x3, y3 = (x1 + x2 - y2 + y1) // 2, (y1 + y2 + x2 - x1) // 2
			x4, y4 = (x1 + x2 + y2 - y1) // 2, (y1 + y2 - x2 + x1) // 2

			if min(x3, y3, x4, y4) < 0 or max(x3, x4) >= n or max(y3, y4) >= m:
				continue

			if s[x3][y3] == '#' and s[x4][y4] == '#':
				ans += 1
	ans //= 2
	
	print(ans)