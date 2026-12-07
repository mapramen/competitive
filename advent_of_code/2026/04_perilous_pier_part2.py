import sys

def solve(s: str, k: int) -> int | None:
	a: list[str | None] = [None] * k

	for r in range(0, k):
		for i in range(r, len(s), k):
			if s[i] != '?' and a[r] is None:
				a[r] = s[i]
				continue

			if a[r] is not None and s[i] != '?' and s[i] != a[r]:
				return None

	return k

def calculate(s: str) -> int:
	for k in range(1, len(s) + 1):
		if solve(s, k) is not None:
			return k
	return len(s)

if __name__ == "__main__":
	s = str.join("", [line.strip() for line in sys.stdin])
	ans = calculate(s)
	print(ans)