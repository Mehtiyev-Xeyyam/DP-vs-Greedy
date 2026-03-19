def get_all_dependencies(i, dependencies, visited=None):
    if visited is None:
        visited = set()

    for d in dependencies.get(i, []):
        if d not in visited:
            visited.add(d)
            get_all_dependencies(d, dependencies, visited)

    return visited


def dp_solution(cost, value, B, dependencies):
    n = len(cost)
    dp = [0] * (B + 1)

    for i in range(n):
        deps = get_all_dependencies(i, dependencies)
        bundle = deps | {i}

        total_cost = sum(cost[j] for j in bundle)
        total_value = sum(value[j] for j in bundle)

        for b in range(B, total_cost - 1, -1):
            dp[b] = max(dp[b], dp[b - total_cost] + total_value)

    return dp[B]


def Greedy_Solution_Value(cost, value, B, dependencies):
    n = len(cost)

    items = []
    for i in range(n):
        deps = get_all_dependencies(i, dependencies)
        bundle = deps | {i}

        total_cost = sum(cost[j] for j in bundle)
        total_value = sum(value[j] for j in bundle)

        items.append((total_value, total_cost, bundle))

    items.sort(reverse=True)

    total_cost = 0
    total_value = 0
    selected = set()

    for v, c, bundle in items:
        new_items = bundle - selected
        real_cost = sum(cost[j] for j in new_items)
        real_value = sum(value[j] for j in new_items)

        if total_cost + real_cost <= B:
            total_cost += real_cost
            total_value += real_value
            selected |= new_items

    return total_value


def Greedy_Solution_Ratio(cost, value, B, dependencies):
    n = len(cost)

    items = []
    for i in range(n):
        deps = get_all_dependencies(i, dependencies)
        bundle = deps | {i}

        total_cost = sum(cost[j] for j in bundle)
        total_value = sum(value[j] for j in bundle)

        ratio = total_value / total_cost
        items.append((ratio, total_cost, total_value, bundle))

    items.sort(reverse=True)

    total_cost = 0
    total_value = 0
    selected = set()

    for r, c, v, bundle in items:
        new_items = bundle - selected
        real_cost = sum(cost[j] for j in new_items)
        real_value = sum(value[j] for j in new_items)

        if total_cost + real_cost <= B:
            total_cost += real_cost
            total_value += real_value
            selected |= new_items

    return total_value


def gap(dp_val, greedy_val):
    if dp_val == 0:
        return 0
    return (dp_val - greedy_val) / dp_val * 100


def compare(cost, value, B, dependencies):
    dp_val = dp_solution(cost, value, B, dependencies)
    g_ratio = Greedy_Solution_Ratio(cost, value, B, dependencies)
    g_value = Greedy_Solution_Value(cost, value, B, dependencies)

    print("Budget:", B)
    print("DP:", dp_val)
    print("Greedy Ratio:", g_ratio, " Gap:", round(gap(dp_val, g_ratio), 2), "%")
    print("Greedy Value:", g_value, " Gap:", round(gap(dp_val, g_value), 2), "%")


tests = [
    ([30, 20, 10, 40, 30], [20, 50, 10, 30, 40], 100, {4:[1], 1:[0], 3:[2]}),
    ([10, 20, 30], [60, 100, 120], 50, {2:[1]}),
    ([5, 4, 6, 3], [10, 40, 30, 50], 10, {3:[2]}),
    ([1, 2, 3], [1, 2, 5], 5, {}),
    ([10, 20, 30], [60, 100, 120], 50, {2:[1]})
]

for cost, value, B, dependencies in tests:
    compare(cost, value, B, dependencies)
