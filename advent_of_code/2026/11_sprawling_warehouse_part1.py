import sys

def execute(acc: int, line: str) -> int:
	print(f"acc: {acc}, line: {line}")
	instruction, *condition = line.split(" if ")
	print(f"instruction: {instruction}, condition: {condition}")

	# Check condition
	if condition:
		_, op, value = condition[0].split(" ")
		value = int(value)

		if op == "<" and not acc < value:
			return acc
		if op == ">" and not acc > value:
			return acc

	# Execute instruction
	expression = instruction.replace("acc = ", "")

	if expression.startswith("acc + "):
		acc += int(expression[6:])
	else:
		acc = int(expression.split(" - acc")[0]) - acc

	return acc

if __name__ == "__main__":
	acc = 2026

	for line in sys.stdin:
		acc = execute(acc, line.strip())

	print(acc)