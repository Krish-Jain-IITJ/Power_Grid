import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load the CSV
df = pd.read_csv('tuning_results.csv')

# List of parameters to plot
params = ['lr', 'gamma', 'batch_size', 'train_freq', 'target_update_tau', 'temporal_dim', 'n_layers', 'hidden_0', 'hidden_1', 'hidden_2', 'eps_decay_steps', 'replay_capacity', 'per_alpha', 'per_beta_start', 'per_beta_steps', 'eps_end', 'min_replay']

# Create subplots
fig, axes = plt.subplots(nrows=5, ncols=4, figsize=(20, 25))
axes = axes.flatten()

for i, param in enumerate(params):
    ax = axes[i]
    ax.scatter(df[param], df['mean_reward'], alpha=0.6)
    ax.set_xlabel(param)
    ax.set_ylabel('Mean Reward')
    ax.set_title(f'{param} vs Mean Reward')
    ax.grid(True, alpha=0.3)

# Hide any unused subplots
for j in range(len(params), len(axes)):
    axes[j].set_visible(False)

plt.tight_layout()
plt.savefig('all_params_vs_reward.png', dpi=150, bbox_inches='tight')
# plt.show()  # Commented out to avoid blocking

print("Plots saved to all_params_vs_reward.png")

# To find optimal for temporal_dim (assuming s is temporal_dim)
temporal_dim_values = df['temporal_dim'].unique()
best_rewards = []
for val in temporal_dim_values:
    subset = df[df['temporal_dim'] == val]
    best_rewards.append(subset['mean_reward'].max())

optimal_temporal_dim = temporal_dim_values[np.argmax(best_rewards)]
print(f"Optimal temporal_dim (s): {optimal_temporal_dim}")