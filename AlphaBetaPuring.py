MAX, MIN = 1000, -1000

def alpha_beta_pruning(depth, node_index, maximizing_player, values, alpha, beta):
    
    # Leaf node condition
    if depth == 3:
        return values[node_index]

    if maximizing_player:
        best = MIN

        for i in range(2):  # Two children
            val = alpha_beta_pruning(depth + 1, node_index * 2 + i,
                                     False, values, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)

            if beta <= alpha:
                break  # Beta cut-off

        return best

    else:
        best = MAX

        for i in range(2):
            val = alpha_beta_pruning(depth + 1, node_index * 2 + i,
                                     True, values, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)

            if beta <= alpha:
                break  # Alpha cut-off

        return best


# ---- MAIN ----
values = [3, 5, 6, 9, 1, 2, 0, -1]

result = alpha_beta_pruning(0, 0, True, values, MIN, MAX)
print("Optimal value:", result)