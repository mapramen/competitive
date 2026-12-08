def read_input():
	seed = input().split(":", 1)[1].strip()
	password_start = int(input().split(":", 1)[1].strip())
	password_length = int(input().split(":", 1)[1].strip())
	return seed, password_start, password_length

def get_char(s: str, length: int, k: int, i: int) -> str:
	while k > 0:
		first_part_length = length - k
		if i < first_part_length:
			length = first_part_length
			k -= 1
		else:
			i -= first_part_length
			i = 2 * (k - 1) - i
			length = first_part_length
			k -= 1
	return s[i]

def solve(s: str, password_start: int, password_length: int) -> str:
	required_length = password_start + password_length
	n = len(s)

	k = 0
	while n < required_length:
		k += 1
		n += k

	return "".join(get_char(s, n, k, i) for i in range(password_start - 1, password_start - 1 + password_length))

if __name__ == "__main__":
	s, password_start, password_length = read_input()
	print(solve(s, 10 ** 14 + password_start, password_length))