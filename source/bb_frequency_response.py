import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import chirp, savgol_filter
from pathlib import Path
from blackbox import blackbox
from matplotlib.ticker import FixedLocator, FuncFormatter


def analyze_frequency_response():
    fs = 44100
    T = 20.0

    output_path = Path('output')
    output_path.mkdir(parents=True, exist_ok=True)

    N = int(fs * T)
    t = np.linspace(0, T, N)
    sweep = chirp(t, f0=20, f1=20000, t1=T, method='logarithmic')
    y_sweep = blackbox(sweep, fs)

    S = np.fft.rfft(sweep)
    Y = np.fft.rfft(y_sweep)
    freqs = np.fft.rfftfreq(N, 1 / fs)

    H = Y / (S + 1e-12)
    H_db = 20 * np.log10(np.abs(H) + 1e-12)

    log_freqs = np.logspace(np.log10(20), np.log10(20000), 1000)
    H_db_log = np.interp(log_freqs, freqs, H_db)
    H_ref_log = np.zeros_like(H_db_log)

    window_length = 301 if 301 < len(H_db_log) else (len(H_db_log) // 2 * 2 + 1)
    H_db_smooth = savgol_filter(H_db_log, window_length, 3)

    plt.rcParams["font.size"] = 10
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(log_freqs, H_ref_log, color="#8b0000", lw=1.2, label='Input (flat)')
    ax.plot(log_freqs, H_db_smooth, color="#0055aa", lw=1.2, label='Output (BlackBox)')
    ax.set_xscale("log")
    ax.set_xlim(20, 20000)
    xt = [20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000]
    ax.xaxis.set_major_locator(FixedLocator(xt))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{int(x/1000)} k" if x >= 1000 else f"{int(x)}"))
    ax.set_xlabel("Frequency [Hz]")
    ax.set_ylim(-60, 5)
    ax.set_ylabel("Level [dB re. full scale]")
    ax.grid(which="both", color="#666", alpha=0.3, ls="-")
    ax.set_title("Amplitude Frequency Response (Log Sweep, BlackBox)", pad=10)
    ax.legend()
    fig.tight_layout()
    plt.savefig(output_path / 'amplitude_freq_response.png', dpi=300)
    plt.show()
    plt.close(fig)
    print(f"Saved → {output_path / 'amplitude_freq_response.png'}")


if __name__ == "__main__":
    analyze_frequency_response()
