
"""
Reinforcement Learning Defensive Simulation
Algorithm: Tabular Q-Learning

Educational simulation using synthetic security alerts.
No real systems or files are accessed.
"""

import random

random.seed(42)

ALERTS = {
    0: "Low Severity",
    1: "Medium Severity",
    2: "High Severity"
}

ACTIONS = {
    0: "Prioritize Investigation",
    1: "Defer Investigation"
}

# Synthetic rewards for defensive alert prioritization
REWARDS = [
    [-2, 1],
    [5, -5],
    [8, -8]
]

# Simulated state transitions
NEXT_STATE = [
    [0, 1],
    [0, 2],
    [1, 2]
]

q_table = [[0.0, 0.0] for _ in ALERTS]

learning_rate = 0.1
discount_factor = 0.9
exploration_rate = 0.1

episodes = 15000
steps_per_episode = 12


def choose_action(state):
    if random.random() < exploration_rate:
        return random.randint(0, 1)

    return max(
        range(len(ACTIONS)),
        key=lambda action: q_table[state][action]
    )


def train_agent():
    for _ in range(episodes):
        state = random.randint(0, 2)

        for _ in range(steps_per_episode):
            action = choose_action(state)

            reward = REWARDS[state][action]
            next_state = NEXT_STATE[state][action]

            old_value = q_table[state][action]

            best_next_value = max(q_table[next_state])

            td_target = (
                reward
                + discount_factor * best_next_value
            )

            q_table[state][action] = (
                old_value
                + learning_rate * (td_target - old_value)
            )

            state = next_state


def display_results():
    print("\n=== Q-LEARNING DEFENSIVE SIMULATION ===")
    print(f"Training episodes: {episodes}")

    print("\nLearned Q-table:")

    for state, severity in ALERTS.items():
        print(f"\n{severity}")

        for action, action_name in ACTIONS.items():
            print(
                f"{action_name}: "
                f"{q_table[state][action]:.2f}"
            )

    print("\n=== LEARNED DEFENSIVE POLICY ===")

    for state, severity in ALERTS.items():
        best_action = max(
            range(len(ACTIONS)),
            key=lambda action: q_table[state][action]
        )

        print(
            f"{severity} -> {ACTIONS[best_action]}"
        )

    print("\nQ-learning simulation completed.")
    print("Only synthetic security alerts were used.")


if __name__ == "__main__":
    train_agent()
    display_results()
