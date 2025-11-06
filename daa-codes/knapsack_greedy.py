def fractional_knapsack(value, weight, capacity):
    n = len(value)
    ratio = []

    # Step 1: Calculate value-to-weight ratio
    for i in range(n):
        ratio.append((value[i] / weight[i], value[i], weight[i], i + 1))

    # Step 2: Sort items by ratio (descending)
    ratio.sort(reverse=True)

    total_value = 0
    chosen_items = []

    # Step 3: Pick items greedily
    for r, v, w, item_no in ratio:
        if capacity >= w:
            # Take the whole item
            total_value += v
            capacity -= w
            chosen_items.append((item_no, w, v, 1.0))
        else:
            # Take only the fraction
            fraction = capacity / w
            total_value += v * fraction
            chosen_items.append((item_no, w * fraction, v * fraction, fraction))
            break

    # Step 4: Display results
    print("\nItems chosen:")
    print("Item\tWeight\tValue\tFraction")
    for item, w, v, f in chosen_items:
        print(f"{item}\t{w:.2f}\t{v:.2f}\t{f:.2f}")

    return total_value


if __name__ == "__main__":
    n = int(input("Enter number of items: "))

    value = []
    weight = []

    for i in range(n):
        v = float(input(f"Enter value of item {i + 1}: "))
        w = float(input(f"Enter weight of item {i + 1}: "))
        value.append(v)
        weight.append(w)

    capacity = float(input("Enter capacity of knapsack: "))

    max_value = fractional_knapsack(value, weight, capacity)
    print("\nMaximum value that can be obtained:", round(max_value, 2))
