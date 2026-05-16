def tune_hyperparams(n_trials=5):
    study = optuna.create_study(direction="maximize")
    study.optimize(objective, n_trials=n_trials)
    print("\\n🔥 BEST HYPERPARAMETERS for max reward:")
    print(study.best_params)
    print("Best reward:", study.best_value)
    return study.best_params

