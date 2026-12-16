def value_iteration_step(values: list, transitions: list, rewards: list, gamma: float) -> list[float]:
    """
    Returns one updated floating-point value for every state.
    """
    updated_values = []

    for state_idx, state_actions in enumerate(transitions):
        best_action_value = max(
            rewards[state_idx][action_idx]
            + gamma
            * sum(
                prob * next_val
                for prob, next_val in zip(action_probs, values)
            )
            for action_idx, action_probs in enumerate(state_actions)
        )
        updated_values.append(float(best_action_value))

    return updated_values
    