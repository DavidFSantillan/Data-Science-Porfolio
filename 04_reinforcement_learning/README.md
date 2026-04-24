# 🎮 Module 4 — Reinforcement Learning

> Teaching agents to learn through interaction — from classic Q-tables to Deep Q-Networks with experience replay. This module implements RL algorithms with clean Keras code.

---

## 📓 Notebooks

| Notebook | Framework | Algorithm |
|----------|-----------|-----------|
| `m04_n01_m06l01_lab_building_a_deep_q_network_with_keras.ipynb` | Keras | Tabular Q-Learning — state-action value table, ε-greedy policy |
| `m04_n02_m06l01_lab_building_a_deep_q_network_with_keras_1.ipynb` | Keras | DQN — neural network function approximation, experience replay |
| `m04_n03_m06l01_lab_implementing_q_learning_in_keras.ipynb` | Keras | DQN variant / extended version — tuned hyperparameters, target network |

---

## 🧠 Skills Covered

### Tabular Q-Learning
- **Bellman equation** — recursive value update: `Q(s,a) ← Q(s,a) + α[r + γ·max Q(s',a') - Q(s,a)]`
- **ε-greedy exploration** — balancing exploration vs. exploitation
- **Q-table construction** — state discretisation, policy extraction

### Deep Q-Network (DQN)
- **Function approximation** — replacing Q-table with a neural network
- **Experience replay buffer** — breaking correlation between consecutive samples
- **Target network** — separate frozen network for stable TD targets
- **Reward shaping** — designing reward signals that drive learning
- **Training stability** — gradient clipping, learning rate scheduling

### RL Concepts
- **Markov Decision Process (MDP)** — states, actions, rewards, transitions
- **Discount factor γ** — balancing immediate vs. future rewards
- **Policy evaluation vs. improvement** — the core RL loop

---

## 📐 Algorithm Comparison

| Property | Tabular Q-Learning | DQN |
|----------|-------------------|-----|
| State space | Discrete / small | Continuous / large |
| Memory | Q-table (explicit) | Neural network weights |
| Convergence | Guaranteed (tabular MDP) | Approximate |
| Scalability | ❌ | ✅ |
| Replay buffer | ❌ | ✅ |

---

## 💡 Key Insight

> DQN (Mnih et al., 2015) was the first algorithm to achieve human-level performance on Atari games using only raw pixels. The experience replay and target network tricks remain foundational to modern RL.

---

## 🔗 Related Modules

- [Deep Learning — CNN & NN](../02_deep_learning_cnn_nn/) — neural network building blocks used in DQN
