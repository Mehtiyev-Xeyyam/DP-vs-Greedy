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

        # 0/1 knapsack backward
        for b in range(B, total_cost - 1, -1):
            dp[b] = max(dp[b], dp[b - total_cost] + total_value)

    return dp[B]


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
        if total_cost + c <= B:
            # avoidingf double counting if item is already in selected items
            new_items = bundle - selected
            real_cost = sum(cost[j] for j in new_items)
            real_value = sum(value[j] for j in new_items)

            if total_cost + real_cost <= B:
                total_cost += real_cost
                total_value += real_value


    return total_value

cost = [30, 20, 10, 40, 30]
value = [20, 50, 10, 30, 40]
B = 100

dependencies = {
    4: [1],
    1: [0],
    3: [2]
}

print("DP:", dp_solution(cost, value, B, dependencies))
print("Greedy:", Greedy_Solution_Ratio(cost, value, B, dependencies))