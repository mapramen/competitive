import sys
from typing import Callable, Iterator

def parse_buttons(s: str) -> Iterator[Callable[[int], int]]:
	for op_str in s.split(" "):
		op_str = op_str.strip('[]')

		if op_str == "bksp":
			yield lambda x: x // 10
		elif op_str == "oct":
			yield lambda x: int(format(x, "o"))
		elif op_str.startswith("*"):
			a = int(op_str[1:])
			yield lambda x, a=a: x * a
		elif op_str.startswith("/"):
			a = int(op_str[1:])
			yield lambda x, a=a: x // a
		elif "->" in op_str:
			a, b = map(int, op_str.split("->"))
			yield lambda x, a=a, b=b: int(str(x).replace(str(a), str(b)))
		else:
			a = int(op_str)
			yield lambda x, a=a: int(str(a) if x == 0 else str(x) + str(a))

def solve(s: str) -> int:
	operations = list(parse_buttons(s))

	S: set[int] = set([0])
	Q: list[int] = [0]
	
	while Q:
		x = Q.pop(0)
		for op in operations:
			y = op(x)

			if len(str(y)) <= 4 and y not in S:
				S.add(y)
				Q.append(y)
	
	return sum(S)

if __name__ == "__main__":
	ans = sum(solve(line.strip()) for line in sys.stdin)
	print(ans)