def fractional_knapsack(values, weights, capacity):
    ratio = []
    for i in range(len(values)):
        ratio.append((values[i] / weights[i], values[i], weights[i]))
    ratio.sort(reverse=True)

    total_value = 0
    for r, v, w in ratio:
        if capacity >= w:
            total_value += v
            capacity -= w
        else:
            total_value += r * capacity
            break
    return total_value

values = [60, 100, 120]
weights = [10, 20, 30]
capacity = 50

print("Maximum value in knapsack:", fractional_knapsack(values, weights, capacity))
