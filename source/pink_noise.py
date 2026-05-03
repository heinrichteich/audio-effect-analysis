import numpy as np

try:
    from pyfftw.interfaces.numpy_fft import irfft
except ImportError:
    from numpy.fft import irfft


def pink_noise(N, state=None):
    """-3 dB/octave power density (equal power per octave band)."""
    state = np.random.RandomState() if state is None else state
    uneven = N % 2
    X = state.randn(N // 2 + 1 + uneven) + 1j * state.randn(N // 2 + 1 + uneven)
    S = np.sqrt(np.arange(len(X)) + 1.)  # +1 to avoid divide by zero
    y = (irfft(X / S)).real
    if uneven:
        y = y[:-1]
    return y
