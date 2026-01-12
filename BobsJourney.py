import numpy as np
import matplotlib.pyplot as plt

# --------------------------
# Random Walk: Bob's Journey
# --------------------------
np.random.seed(42)

# Step options: +1 or -1
step_options = np.array([-1, 1])

# Simulate 100 steps
steps = np.random.choice(step_options, size=100)

# Start at 0
positions = np.cumsum(np.insert(steps, 0, 0))  # insert 0 at start
step_numbers = np.arange(0, len(positions))

# Plot
plt.figure(figsize=(10,5))
plt.plot(positions, step_numbers, marker='o', markersize=3, linestyle='-')
plt.title("Journey of Bob", fontsize=16)
plt.xlabel("Position of Bob", fontsize=12)
plt.ylabel("Step Number", fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)

# Annotate 60th step
plt.annotate(
    "Bob's position at 60th step",
    xy=(positions[60], step_numbers[60]),
    xytext=(positions[60]+1, step_numbers[60]+5),
    arrowprops=dict(facecolor="black", shrink=0.05)
)

plt.tight_layout()
plt.show()
