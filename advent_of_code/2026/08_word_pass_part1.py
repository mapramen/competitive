def read_input():
	seed = input().split(":", 1)[1].strip()
	password_start = int(input().split(":", 1)[1].strip())
	password_length = int(input().split(":", 1)[1].strip())
	return seed, password_start, password_length

def solve(s: str, password_start: int, password_length: int) -> str:
	required_length = password_start + password_length
	i = 1
	while len(s) < required_length:
		s += s[i - 1:2*i - 1][::-1]
		i += 1
	return s[password_start - 1:password_start - 1+ password_length]

if __name__ == "__main__":
	s, password_start, password_length = read_input()
	print(solve(s, password_start, password_length))