import sys
from sympy import Expr, Symbol, linsolve

def get_symbol(locations: dict[str, tuple[Symbol, Symbol]], location: str) -> tuple[Symbol, Symbol]:
	if location not in locations:
		x = Symbol(f"{location}_x")
		y = Symbol(f"{location}_y")
		locations[location] = (x, y)
	return locations[location]

def get_variables(locations: dict[str, tuple[Symbol, Symbol]]) -> tuple[Symbol, ...]:
	return tuple(
		symbol
		for location in locations.values()
		for symbol in location
	)

def get_solution(equations: list[Expr], variables: tuple[Symbol, ...]) -> tuple[Expr, ...]:
	solutions = linsolve(equations, variables)
	if not solutions:
		raise ValueError("No solution found")
	return next(iter(solutions))

def get_value(solution: tuple[Expr, ...], variables: tuple[Symbol, ...], location: str) -> Expr:
	x, y = get_symbol({location: (Symbol(f"{location}_x"), Symbol(f"{location}_y"))}, location)
	return solution[variables.index(x)], solution[variables.index(y)]

if __name__ == "__main__":
	locations: dict[str, tuple[Symbol, Symbol]] = {}
	equations: list[Expr] = []
	
	for line in sys.stdin:
		location, _, instruction = line.split(" ", 2)
		x, y = get_symbol(locations, location)

		tokens = instruction.strip().split(" ")

		if len(tokens) == 2:
			px, py = map(int, tokens[1].split(","))
			equations.append(x - px)
			equations.append(y - py)
			continue

		if len(tokens) == 3:
			dx, dy = map(int, tokens[0].split(","))
			sx, sy = get_symbol(locations, tokens[2])
			equations.append(x - (sx + dx))
			equations.append(y - (sy + dy))
			continue

		assert len(tokens) == 4
		
		sx1, sy1 = get_symbol(locations, tokens[1])
		sx2, sy2 = get_symbol(locations, tokens[3])
		equations.append(2 * x - (sx1 + sx2))
		equations.append(2 * y - (sy1 + sy2))
		continue

	variables = get_variables(locations)

	solution = get_solution(equations, variables)

	print(get_value(solution, variables, "SHOVEL"))