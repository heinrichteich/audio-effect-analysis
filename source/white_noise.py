import numpy as np


def white_noise(fs, duration):
    """Generate white noise; duration in seconds."""
    return np.random.normal(0, 1, fs * duration)
