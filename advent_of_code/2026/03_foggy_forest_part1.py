import sys

if __name__ == "__main__":
	s = [line.strip() for line in sys.stdin]

	n, m = len(s), len(s[0])

	ans = 0
	for x in range(n):
		for y in range(m):
			if s[x][y] == '.':
				continue

			for k in range(1, min(x, y) + 1):
				if s[x][y - k] == '#' and s[x - k][y] == '#' and s[x - k][y - k] == '#':
					ans += 1

	print(ans)