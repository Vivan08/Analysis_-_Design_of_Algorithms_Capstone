"""Phase 2: Packing plan using 0/1 Knapsack (Dynamic Programming).

Chooses the set of parcels that fits in the vehicle capacity and maximises
total parcel value (priority + urgency). Time O(n * W), space O(n * W).
"""


def knapsack(parcels, capacity):
    """Return (selected_parcels, total_value, total_weight, dp_table)."""
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        p = parcels[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]                       # skip parcel
            if p.weight <= w:                             # take parcel
                dp[i][w] = max(dp[i][w], dp[i - 1][w - p.weight] + p.value)

    # Backtrack to find which parcels were chosen
    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            p = parcels[i - 1]
            selected.append(p)
            w -= p.weight
    selected.reverse()

    total_weight = sum(p.weight for p in selected)
    return selected, dp[n][capacity], total_weight, dp
