"""
Visualization Helpers
=====================

Some starter code for visualizing oscillator dynamics.
Extend as needed for your experiments.
"""

import numpy as np
import matplotlib.pyplot as plt


def plot_phases_on_circle(theta: np.ndarray, ax=None):
    """
    Plot oscillator phases on the unit circle.
    
    Args:
        theta: Array of phases (radians)
        ax: Matplotlib axis (creates new if None)
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(6, 6))
    
    # Draw unit circle
    circle_theta = np.linspace(0, 2*np.pi, 100)
    ax.plot(np.cos(circle_theta), np.sin(circle_theta), 'k-', alpha=0.3)
    
    # Plot oscillators as points on circle
    x = np.cos(theta)
    y = np.sin(theta)
    ax.scatter(x, y, s=50, alpha=0.7)
    
    # TODO: Add order parameter vector (mean direction)
    
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.5, 1.5)
    ax.set_aspect('equal')
    ax.set_title('Oscillator Phases')
    
    return ax


def plot_order_parameter(times: np.ndarray, r_values: np.ndarray):
    """
    Plot the order parameter r over time.
    
    This shows the synchronization dynamics.
    """
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(times, r_values, 'b-', linewidth=2)
    ax.set_xlabel('Time')
    ax.set_ylabel('Order Parameter r')
    ax.set_ylim(0, 1)
    ax.set_title('Synchronization Over Time')
    ax.axhline(y=0.5, color='r', linestyle='--', alpha=0.5, label='Partial sync')
    ax.legend()
    plt.tight_layout()
    return fig, ax


# TODO: Add animation function for watching synchronization in real-time
# Hint: Use matplotlib.animation.FuncAnimation


if __name__ == "__main__":
    # Quick test with random phases
    test_theta = np.random.uniform(0, 2*np.pi, 20)
    plot_phases_on_circle(test_theta)
    plt.show()

