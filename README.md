
<div align="center">

<img src="assets/logo.png" width="420" alt="Vigilante AI Logo">

# VIGILANTE AI

### Autonomous Multi-Agent Simulation & Predictive Intelligence Platform

**Simulate. Adapt. Learn.**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Tests](https://img.shields.io/badge/Tests-20%20Passed-brightgreen)
![Version](https://img.shields.io/badge/Version-1.0-cyan)
![AI](https://img.shields.io/badge/AI-Reinforcement%20Learning-purple)
![Architecture](https://img.shields.io/badge/Architecture-Modular-orange)

</div>

---

## Overview

VIGILANTE AI is a modular, locally executed artificial
intelligence simulation platform designed to investigate
autonomous navigation, multi-agent coordination,
environmental adaptation and probabilistic mission outcomes.

The platform combines classical search algorithms,
reactive planning, Monte Carlo simulation, tabular
reinforcement learning and data-grounded local language
model analysis within a unified desktop command centre.

Vigilante is an experimental research and educational
platform rather than a validated real-world deployment system.

## Key Features

- Autonomous agent perception, memory and decision-making.
- A* and Dijkstra pathfinding implemented from scratch.
- Interactive goal-oriented navigation.
- Multi-agent coordination and collision prevention.
- Occupancy-aware dynamic route replanning.
- Dynamic environmental obstacle generation.
- Monte Carlo predictive simulations.
- Comparative scenario benchmarking.
- Wilson statistical confidence intervals.
- Tabular Q-learning implemented from scratch.
- Trained policy visualization.
- Local LLM integration through Ollama.
- Deterministic statistical analysis.
- Interactive desktop command centre.
- JSON and CSV experimental data export.
- Automated testing with Pytest.

## System Architecture

```mermaid
flowchart TD
    UI[Vigilante Command Centre]
    UI --> NAV[Single-Agent Navigation]
    UI --> MULTI[Multi-Agent Simulation]
    UI --> ADAPT[Adaptive Environment]
    UI --> MC[Monte Carlo Engine]
    UI --> RL[Reinforcement Learning]
    UI --> AI[Hybrid Intelligence]

    NAV --> WORLD[Grid World Engine]
    MULTI --> WORLD
    ADAPT --> WORLD

    WORLD --> PATH[A-Star and Dijkstra]
    MULTI --> PLAN[Collision Avoidance and Replanning]
    ADAPT --> EVENTS[Environmental Event Engine]

    MC --> DATA[Experimental Data]
    RL --> DATA
    DATA --> FACTS[Deterministic Analytics]
    FACTS --> AI
    AI --> LLM[Local Ollama Model]
```

## Experimental Results

The comparative experiment suite evaluated eight
configurations over 800 simulation trials involving
11,500 autonomous agent instances.

| Scenario | Mission Success | Agent Completion | Avg. Ticks |
|---|---:|---:|---:|
| Static Baseline | 99% | 99.90% | 36.52 |
| Adaptive Baseline | 99% | 99.90% | 44.58 |
| Low Population | 99% | 99.80% | 44.60 |
| High Population | 96% | 99.80% | 61.20 |
| Extreme Population | 85% | 99.55% | 117.85 |
| Low Complexity | 100% | 100% | 34.77 |
| High Complexity | 59% | 87.30% | 195.32 |
| Frequent Disruptions | 91% | 99.10% | 108.96 |

### Aggregate Results

- Total comparative trials: 800
- Successful missions: 728
- Unsuccessful missions: 72
- Combined mission success: 91%
- Total agent instances: 11,500
- Maximum tested population: 40 agents
- Detected collision violations: 0

The combined success rate describes the selected
experimental configurations and should not be interpreted
as a universal mission success probability.

## Pathfinding Benchmark

| Metric | A* | Dijkstra |
|---|---:|---:|
| Path length | 48 | 48 |
| Nodes explored | 311 | 494 |
| Execution time | 2.2637 ms | 2.3504 ms |

A* examined 37.04% fewer nodes in this benchmark
while maintaining an equally optimal path.

Execution times represent a single local benchmark.

## Reinforcement Learning

Vigilante implements tabular Q-learning using NumPy,
without relying on a reinforcement learning framework.

### Training Configuration

| Parameter | Value |
|---|---|
| Training episodes | 3,000 |
| Environment | 10 x 10 grid |
| Action space | 4 |
| Q-table entries | 400 |
| Learning rate | 0.1 |
| Discount factor | 0.95 |
| Initial epsilon | 1.0 |
| Final epsilon | 0.05 |

### Evaluation Results

| Metric | Result |
|---|---:|
| Evaluation episodes | 100 |
| Successful episodes | 100 |
| Evaluation success | 100% |
| Learned path length | 18 |
| A* optimal path length | 18 |
| Path efficiency | 100% |
| Average reward | 83 |

The learned policy achieved optimal navigation on its
fixed training environment. Generalization to unseen
maps has not been established.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application architecture |
| NumPy | Numerical computation and Q-learning |
| Pygame | Interactive simulation rendering |
| Tkinter | Desktop command centre |
| Pillow | Application branding |
| Ollama | Local language model inference |
| Llama 3.2 | Experimental analytical interpretation |
| Pytest | Automated validation |
| JSON / CSV | Experimental data persistence |
| Git | Version control |

## Installation

Clone the repository:

```bash
git clone https://github.com/husainn-7/vigilante-ai.git
cd vigilante-ai
```

Create a virtual environment on Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Generate experimental data and the trained Q-table
if they are not already available:

```bash
python experiment_main.py
python train_main.py
```

Launch the command centre:

```bash
python vigilante.py
```

The local AI analyst additionally requires Ollama
and the following model:

```bash
ollama pull llama3.2:1b
```

Ollama is optional for deterministic analytics and
the simulation engines.

## Application Modules

| Command | Function |
|---|---|
| `python vigilante.py` | Unified command centre |
| `python main.py` | Single-agent navigation |
| `python multi_main.py` | Multi-agent simulation |
| `python adaptive_main.py` | Adaptive simulation |
| `python experiment_main.py` | Comparative experiments |
| `python train_main.py` | Q-learning training |
| `python rl_main.py` | Learned policy visualization |
| `python intelligence_main.py` | Local AI analyst |

## Project Structure

```text
vigilante-ai/
├── agents/
├── analytics/
├── assets/
├── core/
├── dashboard/
├── data/
├── environment/
├── events/
├── intelligence/
├── learning/
├── pathfinding/
├── scenarios/
├── simulation/
├── tests/
├── main.py
├── multi_main.py
├── adaptive_main.py
├── experiment_main.py
├── train_main.py
├── rl_main.py
├── intelligence_main.py
├── vigilante.py
├── requirements.txt
└── README.md
```

## Automated Testing

Execute the test suite:

```bash
python -m pytest tests/test_vigilante.py -v
```

Validated components include:

- Environment generation and boundary validation.
- Pathfinding optimality.
- Unreachable destination detection.
- Autonomous movement.
- Multi-agent collision prevention.
- Environmental event generation.
- Adaptive navigation.
- Q-learning updates.
- Model persistence.
- Experimental data integrity.

Latest recorded result: 20 passed in 1.17 seconds.

Experimental data must be available before running
the data-integrity tests.

## Known Limitations

- Reactive replanning cannot guarantee deadlock-free
  multi-agent navigation.
- High obstacle density reduces mission reliability.
- Environmental disruptions follow an artificial
  simulation model.
- Reinforcement learning uses a fixed map and goal.
- Multi-agent reinforcement learning is not implemented.
- Local LLM interpretations may contain inaccuracies.
- Deterministic statistics remain the authoritative
  source of experimental results.
- Simulation results have not been validated against
  real-world operational data.

## Future Research

- Conflict-Based Search.
- Cooperative multi-agent pathfinding.
- Deep reinforcement learning.
- Generalization across unseen environments.
- Multi-agent reinforcement learning.
- Advanced congestion prediction.
- Larger-scale distributed simulations.

## Author

Developed as an independent artificial intelligence
and software engineering portfolio project.

GitHub: [husainn-7](https://github.com/husainn-7)

---

<div align="center">

**VIGILANTE AI**

Simulate. Adapt. Learn.

</div>

## Application Screenshots

### Command Centre
![Command Centre](assets/screenshots/command_center.png)

### Single-Agent Navigation
![Navigation](assets/screenshots/single_agent.png)

### Multi-Agent Intelligence
![Multi-Agent](assets/screenshots/multi_agent.png)

### Adaptive Environment
![Adaptive Simulation](assets/screenshots/adaptive_simulation.png)

### Reinforcement Learning
![Reinforcement Learning](assets/screenshots/reinforcement_learning.png)

### Predictive Analytics
![Analytics](assets/screenshots/predictive_analytics.png)
