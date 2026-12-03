import sys
import heapq
import math

if __name__ == "__main__":
	freq: dict[int, int] = {}

	for line in sys.stdin:
		num = int(line.strip())
		if num not in freq:
			freq[num] = 0
		freq[num] += 1

	top3 = heapq.nsmallest(3, freq.items(), key=lambda x: x[1])
	ans = math.prod(num for num, _ in top3)
	print(ans)