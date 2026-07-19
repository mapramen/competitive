def calculate(n: int) -> float:
	dp = [0.0] * (n + 1)

	for _  in range(2):
		for j in range(n - 1, -1, -1):
			p = (j + 1) / (2 * n)
			dp[j] = (1 + dp[j] / (2 * n) + (1 - 2 * p) * dp[j + 1]) / (1 - p)
	return dp[0]

print(f"{calculate(500):.8f}")