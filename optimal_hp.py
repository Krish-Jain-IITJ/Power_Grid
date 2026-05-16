from train_dqn import HParams, train, HP
# Optimal hyperparams from tuning
HP.lr = 0.00010366076394048103
HP.gamma = 0.9604108535630614
HP.batch_size = 256
HP.train_freq = 5
HP.target_update_tau = 0.004916501909827672
HP.temporal_dim = 23
HP.n_layers = 5
HP.hidden_dims = [256, 256, 384, 256, 256]  # 5 layers
HP.eps_decay_steps = 8760
HP.replay_capacity = 149693
HP.per_alpha = 0.5724075002664932
HP.per_beta_start = 0.29379197646808053
HP.per_beta_steps = 24195
HP.eps_end = 0.02784810394578756
HP.min_replay = 3425
print("Optimal HP loaded.")
print("Ensure C++ sim running: PRML_project/build/powergrid_rl.exe")
train(n_episodes=200)

