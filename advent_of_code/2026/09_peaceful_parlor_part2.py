
import sys
from collections import deque

sys.setrecursionlimit(30000)

DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

PIPE_MASKS = [
    0b0101,  # |
    0b1010,  # -
    0b0110,  # F
    0b1100,  # 7
    0b0011,  # L
    0b1001,  # J
]


def get_mask_from_char(c: str) -> int:
    match c:
        case '.': return 0b1111
        case '|': return 0b0101
        case '-': return 0b1010
        case 'F': return 0b0110
        case '7': return 0b1100
        case 'L': return 0b0011
        case 'J': return 0b1001
        case _: return 0b0000


def get_char_from_mask(mask: int) -> str:
    if mask.bit_count() == 3:
        return 'T'

    match mask:
        case 0b0101: return '|'
        case 0b1010: return '-'
        case 0b0110: return 'F'
        case 0b1100: return '7'
        case 0b0011: return 'L'
        case 0b1001: return 'J'
        case 0b1111: return '.'
        case 0b0000: return '#'
        case _: raise ValueError(f"Unknown mask: {mask}")


def get_cost_for_char(c: str) -> int:
    match c:
        case '|': return 2
        case '-': return 3
        case 'F': return 5
        case '7': return 7
        case 'L': return 11
        case 'J': return 13
        case _: return 0


def get_candidate_mask(
    A: list[list[int]],
    x: int,
    y: int,
    directions: list[tuple[int, int]]
) -> int:
    n, m = len(A), len(A[0])

    possible_mask, continue_mask = A[x][y], 0

    for d, (dx, dy) in enumerate(directions):
        nx, ny = x + dx, y + dy
        nmask = A[nx][ny] if 0 <= nx < n and 0 <= ny < m else 0

        if nmask.bit_count() == 4:
            continue

        if (nmask & (1 << (d ^ 2))) == 0:
            possible_mask &= ~(1 << d)

        if nmask.bit_count() == 2 and nmask & (1 << (d ^ 2)):
            continue_mask |= 1 << d

    return continue_mask if continue_mask.bit_count() == 2 else possible_mask


def propagate(s: list[str]) -> list[list[int]]:
    n, m = len(s), len(s[0])

    A = [
        [get_mask_from_char(s[x][y]) for y in range(m)]
        for x in range(n)
    ]

    Q = deque((x, y) for x in range(n) for y in range(m))

    while Q:
        x, y = Q.popleft()

        if A[x][y].bit_count() <= 2:
            continue

        old_mask = A[x][y]
        new_mask = get_candidate_mask(A, x, y, DIRECTIONS)

        A[x][y] = new_mask

        if new_mask != old_mask and new_mask.bit_count() == 2:
            for dx, dy in DIRECTIONS:
                nx, ny = x + dx, y + dy

                if 0 <= nx < n and 0 <= ny < m:
                    Q.append((nx, ny))

    return A


def get_neighbors(n: int, m: int) -> list[list[int]]:
    neighbors = [[-1] * 4 for _ in range(n * m)]

    for x in range(n):
        for y in range(m):
            i = x * m + y

            for d, (dx, dy) in enumerate(DIRECTIONS):
                nx, ny = x + dx, y + dy

                if 0 <= nx < n and 0 <= ny < m:
                    neighbors[i][d] = nx * m + ny

    return neighbors


def find(parent: list[int], x: int) -> int:
    while parent[x] != x:
        x = parent[x]

    return x


def dsu_union(
    parent: list[int],
    size: list[int],
    trail: list[tuple[int, int, int]],
    u: int,
    v: int
) -> bool:
    ru, rv = find(parent, u), find(parent, v)

    if ru == rv:
        return False

    if size[ru] < size[rv]:
        ru, rv = rv, ru

    trail.append((rv, ru, size[ru]))

    parent[rv] = ru
    size[ru] += size[rv]

    return True


def dsu_rollback(
    parent: list[int],
    size: list[int],
    trail: list[tuple[int, int, int]],
    mark: int
):
    while len(trail) > mark:
        child, root, old_size = trail.pop()

        parent[child] = child
        size[root] = old_size


def build_base_dsu(
    domains: list[int],
    is_trace: list[bool],
    neighbors: list[list[int]]
) -> tuple[list[int], list[int], int, int]:
    N = len(domains)

    parent = list(range(N))
    size = [1 if is_trace[i] else 0 for i in range(N)]

    components = sum(is_trace)
    cycle_count = 0

    trail = []

    for i, mask in enumerate(domains):
        if not is_trace[i] or mask.bit_count() != 2:
            continue

        for d, j in enumerate(neighbors[i]):
            edge = bool(mask & (1 << d))

            if j == -1 or not is_trace[j]:
                if edge:
                    raise ValueError("Pipe connects outside the trace grid")
                continue

            other_mask = domains[j]
            other_edge = bool(other_mask & (1 << (d ^ 2)))

            if other_mask.bit_count() == 2:
                if edge != other_edge:
                    raise ValueError("Incompatible fixed pipes")

                # Process fixed-fixed edges only once.
                if edge and d in (1, 2):
                    if dsu_union(parent, size, trail, i, j):
                        components -= 1
                    else:
                        cycle_count += 1

            elif edge and not other_edge:
                raise ValueError("Fixed pipe connects to an impossible edge")

    return parent, size, components, cycle_count


def get_regions(
    domains: list[int],
    is_trace: list[bool],
    neighbors: list[list[int]]
) -> list[list[int]]:
    N = len(domains)

    unknown = bytearray(
        1 if is_trace[i] and domains[i].bit_count() > 2 else 0
        for i in range(N)
    )

    seen = bytearray(N)
    regions = []

    for start in range(N):
        if not unknown[start] or seen[start]:
            continue

        region = []
        stack = [start]
        seen[start] = 1

        while stack:
            i = stack.pop()
            region.append(i)

            for j in neighbors[i]:
                if j < 0 or not unknown[j] or seen[j]:
                    continue

                seen[j] = 1
                stack.append(j)

        regions.append(region)

    return regions


def get_region_solutions(
    region: list[int],
    domains: list[int],
    neighbors: list[list[int]],
    base_parent: list[int],
    base_size: list[int],
    base_components: int,
    total_unknown: int
) -> tuple[list[int], list[tuple[int, ...]]]:

    def order_key(i: int) -> tuple[int, int]:
        candidate_count = sum(
            1 for mask in PIPE_MASKS
            if not (mask & ~domains[i])
        )

        fixed_neighbors = sum(
            1 for j in neighbors[i]
            if j >= 0 and domains[j].bit_count() == 2
        )

        return candidate_count, -fixed_neighbors

    # Try the most constrained cells first.
    order = sorted(region, key=order_key)

    work = domains.copy()

    parent = base_parent.copy()
    size = base_size.copy()

    trail = []
    choices = []
    solutions = []

    def get_candidates(i: int) -> list[int]:
        candidates = []

        for mask in PIPE_MASKS:
            if mask & ~domains[i]:
                continue

            valid = True

            for d, j in enumerate(neighbors[i]):
                neighbor_mask = work[j] if j >= 0 else 0

                edge = bool(mask & (1 << d))
                other_edge = bool(neighbor_mask & (1 << (d ^ 2)))

                if neighbor_mask == 0 or neighbor_mask.bit_count() == 2:
                    if edge != other_edge:
                        valid = False
                        break

                elif edge and not other_edge:
                    valid = False
                    break

            if valid:
                candidates.append(mask)

        return candidates

    def dfs(k: int, components: int):
        if k == len(order):
            return

        i = order[k]

        for mask in get_candidates(i):
            mark = len(trail)

            work[i] = mask
            new_components = components
            cycle_found = False

            # Connect this tile to already assigned neighbors.
            for d, j in enumerate(neighbors[i]):
                if j < 0 or not (mask & (1 << d)):
                    continue

                neighbor_mask = work[j]

                if neighbor_mask.bit_count() == 2 and neighbor_mask & (1 << (d ^ 2)):
                    if dsu_union(parent, size, trail, i, j):
                        new_components -= 1
                    else:
                        cycle_found = True
                        break

            remaining = total_unknown - (k + 1)

            if cycle_found:
                # A cycle is legal only if every trace is already assigned.
                if remaining == 0 and new_components == 1:
                    choices.append(mask)
                    solutions.append(tuple(choices))
                    choices.pop()

            elif remaining > 0:
                choices.append(mask)

                if k + 1 == len(order):
                    solutions.append(tuple(choices))
                else:
                    dfs(k + 1, new_components)

                choices.pop()

            dsu_rollback(parent, size, trail, mark)
            work[i] = domains[i]

    dfs(0, base_components)

    return order, solutions


def combine_region_solutions(
    region_data: list[tuple[list[int], list[tuple[int, ...]]]],
    domains: list[int],
    neighbors: list[list[int]],
    base_parent: list[int],
    base_size: list[int],
    base_components: int,
    total_unknown: int
) -> list[int]:

    work = domains.copy()

    parent = base_parent.copy()
    size = base_size.copy()

    trail = []

    def dfs(
        k: int,
        components: int,
        remaining: int,
        cycle_found: bool
    ) -> bool:

        if k == len(region_data):
            return remaining == 0 and components == 1 and cycle_found

        order, solutions = region_data[k]

        for solution in solutions:
            mark = len(trail)

            new_components = components
            new_remaining = remaining
            new_cycle_found = cycle_found

            valid = True

            for i, mask in zip(order, solution):
                work[i] = mask
                new_remaining -= 1

                for d, j in enumerate(neighbors[i]):
                    if j < 0 or not (mask & (1 << d)):
                        continue

                    neighbor_mask = work[j]

                    if neighbor_mask.bit_count() == 2 and neighbor_mask & (1 << (d ^ 2)):
                        if dsu_union(parent, size, trail, i, j):
                            new_components -= 1
                        else:
                            if new_remaining != 0 or new_components != 1:
                                valid = False
                                break

                            new_cycle_found = True

                if not valid:
                    break

            if valid and dfs(
                k + 1,
                new_components,
                new_remaining,
                new_cycle_found
            ):
                return True

            for i in order:
                work[i] = domains[i]

            dsu_rollback(parent, size, trail, mark)

        return False

    if not dfs(0, base_components, total_unknown, False):
        raise ValueError("No single-loop solution found")

    return work


def display(A: list[list[int]]):
    for row in A:
        print("".join(get_char_from_mask(mask) for mask in row))


def solve(s: list[str]) -> tuple[list[list[int]], int]:
    n, m = len(s), len(s[0])

    A = propagate(s)

    domains = [
        A[x][y]
        for x in range(n)
        for y in range(m)
    ]

    is_trace = [
        s[i // m][i % m] != '#'
        for i in range(n * m)
    ]

    for i, trace in enumerate(is_trace):
        if trace and domains[i].bit_count() < 2:
            raise ValueError(
                f"Contradiction at ({i // m}, {i % m})"
            )

    neighbors = get_neighbors(n, m)

    total_unknown = sum(
        1 for i, trace in enumerate(is_trace)
        if trace and domains[i].bit_count() > 2
    )

    parent, size, components, cycle_count = build_base_dsu(
        domains, is_trace, neighbors
    )

    if cycle_count:
        if total_unknown or cycle_count != 1 or components != 1:
            raise ValueError("Premature or disconnected loop")

        result = domains

    elif total_unknown == 0:
        raise ValueError("All tiles fixed, but no single loop")

    else:
        regions = get_regions(domains, is_trace, neighbors)

        region_data = []

        for region in regions:
            order, solutions = get_region_solutions(
                region,
                domains,
                neighbors,
                parent,
                size,
                components,
                total_unknown
            )

            if not solutions:
                raise ValueError(
                    f"Region of {len(region)} cells has no filling"
                )

            region_data.append((order, solutions))

        # Enumerate the smallest regions first.
        region_data.sort(key=lambda item: len(item[1]))

        result = combine_region_solutions(
            region_data,
            domains,
            neighbors,
            parent,
            size,
            components,
            total_unknown
        )

    final_A = [
        result[x * m:(x + 1) * m]
        for x in range(n)
    ]

    ans = sum(
        (1 + x + 1000 * y) *
        get_cost_for_char(get_char_from_mask(final_A[x][y]))
        for x in range(n)
        for y in range(m)
    )

    return final_A, ans


if __name__ == "__main__":
    s = [line.strip() for line in sys.stdin if line.strip()]

    A, ans = solve(s)

    display(A)
    print(ans)
