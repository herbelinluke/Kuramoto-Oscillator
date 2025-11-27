"""
Kuramoto Oscillator Simulation
==============================

Your task: Fill in the TODO sections to build understanding.

The Kuramoto model: dθᵢ/dt = ωᵢ + (K/N) Σⱼ sin(θⱼ - θᵢ)
"""

import numpy as np


class KuramotoModel:
    """
    A system of N coupled phase oscillators.
    """
    
    def __init__(self, n_oscillators: int, coupling_strength: float):
        self.N = n_oscillators
        self.K = coupling_strength
        
        # TODO: Initialize phases θ (random in [0, 2π])
        self.theta = None
        
        # TODO: Initialize natural frequencies ω
        # Try: Gaussian distribution centered at 0
        self.omega = None
    
    def compute_derivative(self, theta: np.ndarray) -> np.ndarray:
        """
        Compute dθ/dt for all oscillators.
        
        This is the heart of the Kuramoto model.
        
        TODO: Implement the coupling term
        Hint: For each oscillator i, sum over sin(θⱼ - θᵢ) for all j
        """
        dtheta_dt = np.zeros(self.N)
        
        # Your implementation here
        
        return dtheta_dt
    
    def step(self, dt: float):
        """
        Advance the simulation by one timestep.
        
        TODO: Implement Euler integration (or try Runge-Kutta later)
        """
        pass
    
    def order_parameter(self) -> tuple[float, float]:
        """
        Compute the Kuramoto order parameter.
        
        r·e^(iψ) = (1/N) Σⱼ e^(iθⱼ)
        
        Returns:
            r: synchronization level (0 = incoherent, 1 = fully synchronized)
            psi: average phase
        
        TODO: Implement this
        """
        r = 0.0
        psi = 0.0
        return r, psi


def main():
    """
    Run a basic simulation.
    """
    # Parameters to experiment with
    N = 50           # Number of oscillators
    K = 1.0          # Coupling strength — try varying this!
    dt = 0.01        # Timestep
    T = 20.0         # Total simulation time
    
    model = KuramotoModel(N, K)
    
    # TODO: Run simulation loop
    # TODO: Track order parameter over time
    # TODO: Visualize results
    
    print("Simulation complete. Now visualize your results!")


if __name__ == "__main__":
    main()

