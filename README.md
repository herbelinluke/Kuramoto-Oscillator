# Kuramoto Oscillator Simulation

A hands-on project to understand coupled oscillators and their applications to oscillating neural networks (ONNs) for non-von Neumann computing.

---

## Learning Plan

### Phase 1: Single Oscillator Foundation
- [ ] Implement a single oscillator with phase θ evolving over time
- [ ] Understand the natural frequency ω and how dθ/dt = ω
- [ ] Visualize phase evolution on a unit circle

### Phase 2: The Kuramoto Model
- [ ] Implement the coupling term: `dθᵢ/dt = ωᵢ + (K/N) Σ sin(θⱼ - θᵢ)`
- [ ] Start with 2 oscillators, observe synchronization
- [ ] Scale to N oscillators (try N=10, 50, 100)
- [ ] Experiment with coupling strength K (critical transition!)

### Phase 3: Order Parameter & Synchronization
- [ ] Implement the order parameter: `r·e^(iψ) = (1/N) Σ e^(iθⱼ)`
- [ ] Plot r over time — watch for phase transition
- [ ] Find the critical coupling Kc for your frequency distribution

### Phase 4: Connection to Neural Computing
- [ ] Research: How do ONNs use phase for computation?
- [ ] Implement simple pattern storage using phase relationships
- [ ] Explore: oscillator-based associative memory

---

## The Core Equation

```
dθᵢ/dt = ωᵢ + (K/N) Σⱼ sin(θⱼ - θᵢ)
```

Where:
- `θᵢ` = phase of oscillator i
- `ωᵢ` = natural frequency of oscillator i  
- `K` = coupling strength
- `N` = number of oscillators

---

## Why This Matters for Computing

Traditional von Neumann architectures separate memory and processing. Oscillator-based computing offers:

1. **Parallel processing** — all oscillators evolve simultaneously
2. **Associative memory** — patterns stored as phase relationships
3. **Energy efficiency** — analog dynamics, no clock cycles
4. **Natural optimization** — synchronization = energy minimization

---

## Project Structure

```
├── kuramoto.py          # Core simulation (YOUR IMPLEMENTATION)
├── visualize.py         # Visualization helpers
├── experiments/         # Your experiments go here
└── notes/               # Your learning notes
```

---

## Key Resources

- Strogatz, "From Kuramoto to Crawford" (2000) — the classic review
- Acebrón et al., "The Kuramoto model: A simple paradigm..." (2005)
- Hoppensteadt & Izhikevich, "Oscillatory Neurocomputers" (1999)

---

## Getting Started

```bash
pip install numpy matplotlib
python kuramoto.py
```

Good luck! The "aha" moment when you see spontaneous synchronization emerge is worth the effort.

