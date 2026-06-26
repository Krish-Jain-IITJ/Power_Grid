# Power Grid — DQN-Based Autonomous Grid Management

A reinforcement learning system for autonomous power grid management, combining a high-performance C++ simulator with a Python DQN agent over a ZeroMQ bridge. The agent learns to prevent overloads, balance load, and minimize demand shedding across a 50-substation grid over a full year (8,760 hours) of simulated operation.

---

## Overview

Modern power grids face dynamic demand fluctuations, edge overloads, and cascading failure risks. This project frames grid management as a discrete reinforcement learning problem where a DQN agent observes the real-time state of the grid and selects control actions to maintain stability — without human intervention.

The system consists of three main components:

- **`simulator.cpp`** — A C++ power grid simulator with Raylib visualization, exposing a ZMQ REQ/REP interface
- **`power_grid_env.py`** — A Gymnasium-compatible Python wrapper that communicates with the simulator over ZeroMQ
- **`train_dqn.py`** — The DQN training loop with hyperparameter tuning support via Optuna

---

## Action Space

The agent chooses from 4 discrete actions at each timestep:

| Action | Name | Description |
|---|---|---|
| 0 | `NO_ACTION` | Passive; reward depends entirely on grid state |
| 1 | `REROUTE` | Widest-path load balancing across edges |
| 2 | `THROTTLE_10%` | Shed 10% demand across all 50 substations |
| 3 | `THROTTLE_20%` | Shed 20% demand across all 50 substations |

---

## Observation Space

Each observation is a continuous vector composed of:

- **Edge utilization** — load ratio per transmission edge
- **Substation demands** — current demand at each of the 50 substations
- **Cyclic time features** — 8-dimensional sinusoidal encoding of time-of-day and time-of-year

Observation dimension is discovered dynamically via a ping handshake on environment reset.

---

## Reward Design

The reward signal balances grid efficiency against safety:

- **Positive** — reward for keeping all edges within capacity, low demand shedding
- **Negative** — penalty for overloaded edges (proportional to excess MW beyond capacity)
- **Regional overfit penalty** — an additional `-5.0` penalty if any edge remains continuously overloaded for 24 consecutive hours, discouraging localized exploitation

---

## Architecture

```
┌─────────────────────┐         ZeroMQ REQ/REP          ┌──────────────────────┐
│   Python (DQN Agent) │ ◄──────────────────────────────► │  C++ Simulator        │
│   train_dqn.py       │         tcp://localhost:5556     │  simulator.cpp        │
│   power_grid_env.py  │                                  │  + Raylib Visualizer  │
└─────────────────────┘                                   └──────────────────────┘
```

The Python environment sends JSON commands (`ping`, `reset`, `step`) and receives observations, rewards, and info dicts from the C++ backend.

---

## Project Structure

```
Power_Grid/
├── simulator.cpp           # C++ power grid simulator (Raylib + ZMQ)
├── rl_bridge.h             # C++ structs and ZMQ bridge interface
├── CMakeLists.txt          # Build configuration
├── power_grid_env.py       # Gymnasium environment wrapper (Python ↔ C++)
├── train_dqn.py            # DQN training loop
├── tune_hyperparams.py     # Optuna hyperparameter tuning
├── optimal_hp.py           # Load and apply best hyperparameters
├── plot_tuning.py          # Visualize tuning results
├── plot_all_params.py      # Parameter sensitivity plots
├── Book1.xlsx              # Grid topology / demand data
├── training.xlsx           # Training logs
├── tuning_results.csv      # Optuna trial results
├── Figure_1.png            # Result visualization
├── all_params_vs_reward.png# Hyperparameter sweep plot
├── Parameters (2).pdf      # Grid parameters reference
└── TODO.md                 # Active development notes
```

---

## Getting Started

### Prerequisites

- **C++17** compiler (e.g. `g++`)
- **Raylib** (for the simulator visualizer)
- **ZeroMQ** (`libzmq`)
- **Python 3.10+**
- Python packages: `gymnasium`, `numpy`, `pyzmq`, `torch`, `optuna`, `matplotlib`, `pandas`

### Build the C++ Simulator

```bash
g++ -std=c++17 -lraylib -lzmq simulator.cpp -o powergrid_rl.exe
```

Or with CMake:

```bash
mkdir build && cd build
cmake ..
make
```

### Install Python Dependencies

```bash
pip install gymnasium numpy pyzmq torch optuna matplotlib pandas openpyxl
```

### Run

**1. Start the C++ simulator** (it listens on `tcp://localhost:5556`):

```bash
./powergrid_rl.exe
```

**2. In a separate terminal, start DQN training:**

```bash
python train_dqn.py
```

### Hyperparameter Tuning (Optional)

```bash
python tune_hyperparams.py      # Run Optuna search
python plot_tuning.py           # Visualize results
python plot_all_params.py       # Parameter sensitivity analysis
```

---

## Key Design Choices

**ZeroMQ bridge** — Decouples the high-performance C++ simulation loop from Python's ML ecosystem. The simulator runs at native speed while the Python agent handles neural network inference and gradient updates.

**Curriculum / Continuous mode** — The environment supports a `continuous=True` mode for curriculum training where the simulator is not reset between episodes, allowing the agent to train on a rolling window of the annual demand profile.

**24-hour overload penalty** — Prevents the agent from settling into policies that persistently neglect a single region of the grid (regional overfit).

**Dynamic observation sizing** — The environment pings the simulator on first reset to discover the actual observation dimension, making it robust to changes in grid topology without code edits.

---

## Author

**Krish Jain** — Department of Electrical Engineering, IIT Jodhpur
GitHub: [@Krish-Jain-IITJ](https://github.com/Krish-Jain-IITJ)

---

## License

This project is currently unlicensed. Please contact the author for usage permissions.
