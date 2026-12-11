import sys

def get_char(s: list[str], i: int, j: int) -> str:
	return s[i][j] if i >= 0 and j >= 0 and i < len(s) and j < len(s[0]) else '#'

def get_mask_from_char(c: str) -> int:
	match c:
		case '.':
			return 0b1111
		case '|':
			return 0b0101
		case '-':
			return 0b1010
		case 'F':
			return 0b0110
		case '7':
			return 0b1100
		case 'L':
			return 0b0011
		case 'J':
			return 0b1001
		case _:
			return 0b0000

def get_char_from_mask(mask: int) -> str:
	match mask:
		case 0b0101:
			return '|'
		case 0b1010:
			return '-'
		case 0b0110:
			return 'F'
		case 0b1100:
			return '7'
		case 0b0011:
			return 'L'
		case 0b1001:
			return 'J'
		case 0b1111:
			return '.'
		case 0b0000:
			return '#'
		case _:
			raise ValueError(f"Unknown mask: {mask}")

def get_cost_for_char(c: str) -> int:
	match c:
		case '.':
			return 0
		case '|':
			return 2
		case '-':
			return 3
		case 'F':
			return 5
		case '7':
			return 7
		case 'L':
			return 11
		case 'J':
			return 13
		case '#':
			return 0
		case _:
			raise ValueError(f"Unknown char: {c}")

def get_candidate_mask(A: list[list[int]], x: int, y: int, directions: list[tuple[int, int]]) -> int:
	n, m = len(A), len(A[0])

	possible_mask, continue_mask = 0b1111, 0b0000
	for d, (dx, dy) in enumerate(directions):
		nx, ny = x + dx, y + dy
		nmask = A[nx][ny] if nx >= 0 and ny >= 0 and nx < n and ny < m else 0b0000
		if nmask.bit_count() == 4:
			continue

		if (nmask & (1 << (d ^ 2))) == 0:
			possible_mask &= ~(1 << d)

		if nmask.bit_count() == 2 and nmask & (1 << (d ^ 2)) != 0:
			continue_mask |= (1 << d)

	return continue_mask if continue_mask.bit_count() == 2 else possible_mask

def display(A: list[list[int]]):
	for x in range(len(A)):
		print("".join(get_char_from_mask(A[x][y]) for y in range(len(A[0]))))
	print()

if __name__ == "__main__":
	s = [line.strip() for line in sys.stdin]

	n, m = len(s), len(s[0])

	Q: list[tuple[int, int]] = []
	directions: list[tuple[int, int]] = [(-1, 0), (0, 1), (1, 0), (0, -1)]
	A: list[list[int]] = [[get_mask_from_char(s[x][y]) for y in range(m)] for x in range(n)]

	for x in range(n):
		for y in range(m):
			Q.append((x, y))

	while Q:
		x, y = Q.pop(0)
		mask = A[x][y]

		if mask.bit_count() != 4:
			continue

		mask = get_candidate_mask(A, x, y, directions)
		# print(x, y, mask)

		if mask.bit_count() != 2:
			continue
		
		A[x][y] = mask
		# display(A)

		for (dx, dy) in directions:
			nx, ny = x + dx, y + dy
			if nx >= 0 and ny >= 0 and nx < n and ny < m:
				Q.append((nx, ny))

	display(A)
	ans = sum(sum((1 + x + 1000 * y) * get_cost_for_char(get_char_from_mask(A[x][y])) for y in range(m)) for x in range(n))
	print(ans)