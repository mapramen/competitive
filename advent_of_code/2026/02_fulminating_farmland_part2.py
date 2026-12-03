import sys
waypoint_pattern = "roygbv"

waypoint_indices: dict[str, int] = {c: i for i, c in enumerate(waypoint_pattern)}

def calculate(line: str) -> int:
	S: set[int] = set(waypoint_indices[c] for c in line)

	missing_prefix_count = 0
	for i in range(1, len(waypoint_pattern)):
		if i in S:
			break
		missing_prefix_count += 1
	
	return len(waypoint_pattern) * (len(line) - 1) + missing_prefix_count + 1

if __name__ == "__main__":
	for line in sys.stdin:
		print(calculate(line.strip()))