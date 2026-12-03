import sys

waypoint_pattern = "roygbv"

waypoint_index: dict[str, int] = {c: i for i, c in enumerate(waypoint_pattern)}

def calculate_distance(previous_char: str, current_char: str) -> int:
	if previous_char == current_char:
		return len(waypoint_pattern)
	
	previous_char_index = waypoint_index[previous_char]
	current_char_index = waypoint_index[current_char]
	return current_char_index - previous_char_index if previous_char_index <= current_char_index else len(waypoint_pattern) - previous_char_index + current_char_index

def calculate(line: str) -> int:
	previous_char = "r"

	ans = 0
	for current_char in line:
		ans += calculate_distance(previous_char, current_char)
		previous_char = current_char
	return ans

if __name__ == "__main__":
	for line in sys.stdin:
		print(calculate(line.strip()))