def knapsack_01(value, weight, capacity):
    n = len(value)
    
    # Step 1: Create DP table
    dp = []  # empty list for DP table

    # create rows one by one
    for i in range(n + 1):
        row = [0] * (capacity + 1)  # create one row with all zeros
        dp.append(row)


    # Step 2: Fill DP table
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            #here weight[i-1] means weight and w is total weight
            if weight[i - 1] <= w:
                #profit => value[i-1] and dp[i-1][w-weight[i-1]] it is used to get remaining weight by subtracting from available weight of that object
                #dp[i-1][w] it will find the previously removed item value to get maximum from both item
                dp[i][w] = max(value[i - 1] + dp[i - 1][w - weight[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    # Step 3: Find which items are chosen
    chosen_items = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen_items.append((i, weight[i - 1], value[i - 1]))
            w -= weight[i - 1]

    chosen_items.reverse()  # to keep order same as input

    # Step 4: Display chosen items
    print("\nItems chosen:")
    print("Item\tWeight\tValue")
    for item, w, v in chosen_items:
        print(f"{item}\t{w}\t{v}")

    return dp[n][capacity]


# -------- Main Program --------
if __name__ == "__main__":
    n = int(input("Enter number of items: "))

    value = []
    weight = []

    for i in range(n):
        v = int(input(f"Enter value of item {i + 1}: "))
        w = int(input(f"Enter weight of item {i + 1}: "))
        value.append(v)
        weight.append(w)

    capacity = int(input("Enter capacity of knapsack: "))

    max_value = knapsack_01(value, weight, capacity)
    print("\nMaximum value that can be obtained =", max_value)

