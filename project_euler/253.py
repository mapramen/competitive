from functools import cache

@cache
def dp(m: int, a: tuple[int, ...]) -> float:
	if len(a) == 0:
		return m
	
	ans = 0.0
	b = list(a)
	for i in range(len(b)):
		for x in range(1, b[i] + 1):
			c = b[0:i]
			if x != 1:
				c.append(x - 1)
			if x != b[i]:
				c.append(b[i] - x)
			c.extend(b[i + 1:])
			c.sort()
			ans += dp(max(m, len(c)), tuple(c))

	return ans / sum(a)

def calculate(n: int) -> float:
	return dp(1, (n,))

print(f"{calculate(10):.6f}")
print(f"{calculate(40):.6f}")