import math


def alpha_beta(depth, node_index, maximizing_player, values, alpha, beta, max_depth):
    if depth == max_depth:
        return values[node_index]

    if maximizing_player:
        best = -math.inf
        for i in range(2):  # Binary game tree
            val = alpha_beta(
                depth + 1, node_index * 2 + i, False, values, alpha, beta, max_depth
            )
            best = max(best, val)
            alpha = max(alpha, best)
            if beta <= alpha:
                break  # Beta cut-off
        return best
    else:
        best = math.inf
        for i in range(2):
            val = alpha_beta(
                depth + 1, node_index * 2 + i, True, values, alpha, beta, max_depth
            )
            best = min(best, val)
            beta = min(beta, best)
            if beta <= alpha:
                break  # Alpha cut-off
        return best


if __name__ == "__main__":
    # Leaf node values for a tree of depth 3 (2^3 = 8 leaves)
    leaf_values = [3, 5, 6, 9, 1, 2, 0, -1]
    tree_depth = int(math.log2(len(leaf_values)))

    optimal_value = alpha_beta(0, 0, True, leaf_values, -math.inf, math.inf, tree_depth)
    print("Optimal Value using Alpha-Beta Pruning:", optimal_value)
