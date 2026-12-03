import sys
waypoint_pattern = "roygbv"

waypoint_indices: dict[str, int] = {c: i for i, c in enumerate(waypoint_pattern)}

def calculate_distance(previous_char_index: int, current_char_index: int) -> int:
	if previous_char_index == current_char_index:
		return len(waypoint_pattern)
	
	if previous_char_index <= current_char_index:
		return current_char_index - previous_char_index
	
	return len(waypoint_pattern) - previous_char_index + current_char_index

def calculate(line: str) -> int:
	S: set[int] = set(waypoint_indices[c] for c in line)

	dp: list[list[int]] = [[-sys.maxsize] * len(waypoint_pattern) for _ in range(1 << len(waypoint_pattern))]

	for i in S:
		dp[1 << i][i] = calculate_distance(waypoint_indices["r"], i)

	for mask in range(1 << len(waypoint_pattern)):
		for i in range(len(waypoint_pattern)):
			if not (mask & (1 << i)):
				continue
			for j in range(len(waypoint_pattern)):
				if mask & (1 << j) or j not in S:
					continue
				next_mask = mask | (1 << j)
				dp[next_mask][j] = max(dp[next_mask][j], dp[mask][i] + calculate_distance(i, j))
	
	delta_ans = max(max(row) for row in dp)
	return len(waypoint_pattern) * (len(line) - len(S)) + delta_ans

if __name__ == "__main__":
	for line in sys.stdin:
		print(calculate(line.strip()))