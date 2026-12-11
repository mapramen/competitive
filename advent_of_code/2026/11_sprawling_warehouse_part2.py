import sys
from typing import Iterator

def apply_instruction(instruction: str, interval: tuple[int, int]) -> tuple[int, int]:
	l, r = interval
	expression = instruction.replace("acc = ", "")

	if expression.startswith("acc + "):
		c = int(expression[6:])
		return (l - c, r - c)
	else:
		c = int(expression.split(" - acc")[0])
		return (c - r, c - l)

def execute(line: str, interval: tuple[int, int]) -> Iterator[tuple[int, int]]:
	# print(f"y: {y}, line: {line}")
	instruction, *condition = line.split(" if ")
	# print(f"instruction: {instruction}, condition: {condition}")

	if not condition:
		yield apply_instruction(instruction, interval)
		return

	l_with_instruction, r_with_instruction = apply_instruction(instruction, interval)
	l_without_instruction, r_without_instruction = interval

	_, op, value = condition[0].split(" ")
	value = int(value)

	if op == "<":
		if r_with_instruction < value:
			yield (l_with_instruction, r_with_instruction)
		elif l_with_instruction < value:
			yield (l_with_instruction, value - 1)

		if value <= l_without_instruction:
			yield (l_without_instruction, r_without_instruction)
		elif value <= r_without_instruction:
			yield (value, r_without_instruction)
		return
	
	if op == ">":
		if l_with_instruction > value:
			yield (l_with_instruction, r_with_instruction)
		elif r_with_instruction > value:
			yield (value + 1, r_with_instruction)

		if r_without_instruction <= value:
			yield (l_without_instruction, r_without_instruction)
		elif l_without_instruction <= value:
			yield (l_without_instruction, value)
		return

	assert False, f"Unsupported operator: {op}"

def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
	if not intervals:
		return []
	intervals.sort()
	merged = [intervals[0]]
	for start, end in intervals[1:]:
		last_start, last_end = merged[-1]
		if start <= last_end + 1:
			merged[-1] = (last_start, max(last_end, end))
		else:
			merged.append((start, end))
	return merged

if __name__ == "__main__":
	lines = [line.strip() for line in sys.stdin]

	intervals: list[tuple[int, int]] = [(2026, 2026)]
	for line in lines[::-1]:
		intervals = [new_interval for interval in intervals for new_interval in execute(line, interval)]
		intervals = merge_intervals(intervals)
		print(f"intervals_cnt = {len(intervals)} intervals_size = {sum(r - l + 1 for l, r in intervals)}")