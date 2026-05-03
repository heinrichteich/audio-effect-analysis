import numpy as np
import scipy.io.wavfile as wav
from pathlib import Path
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox

root_path = Path(__file__).parent.parent.resolve()
i_path = root_path / "assets" / "spoken.wav"
output_path = root_path / "output"

a, b = 1.1, 0
fs = 44100
freq = 500

dummy_input = np.arange(-1.1, 1.1, 0.1)


def fx_nl(input_array, a, b):
    return np.sinh(a * input_array + b)


def plot_transfer_functions(input_amplitude, output_amplitude, input_label, output_label):
    plt.figure(figsize=(8, 6))
    plt.plot(input_amplitude, output_amplitude)
    plt.plot(input_amplitude, 1.1 * input_amplitude)  # reference line at gain = 1.1
    plt.xlabel(input_label)
    plt.ylabel(output_label)
    plt.title("Transfer Function")
    plt.grid(True)
    plt.savefig(root_path / "output" / "transfer_function.png", dpi=300)
    print(f"Saved → {root_path / 'output' / 'transfer_function.png'}")
    plt.show()

    plt.figure(figsize=(8, 6))
    plt.plot(input_amplitude, output_amplitude / input_amplitude)
    plt.plot(input_amplitude, input_amplitude / input_amplitude * 1.1)
    plt.xlabel("Input")
    plt.ylabel("Gain")
    plt.title("Gain")
    plt.grid(True)
    plt.savefig(root_path / "output" / "gain_function.png", dpi=300)
    print(f"Saved → {root_path / 'output' / 'gain_function.png'}")
    plt.show()


def generate_sine(freq, duration=1, fs=48000, amplitude=1):
    t = np.arange(0, duration, 1 / fs)
    return amplitude * np.sin(2 * np.pi * freq * t)


def calculate_thd():
    sine_array = generate_sine(freq)
    non_linear_sine = fx_nl(sine_array, a, b)

    Y = np.fft.fft(non_linear_sine)
    N = len(non_linear_sine)
    freq_array = np.fft.fftfreq(N, 1 / fs)

    mask = freq_array > 0
    freq_array = freq_array[mask]
    Y = np.abs(Y[mask])

    def find_freq(f_arr, target):
        return np.argmin(np.abs(f_arr - target))

    U1 = Y[find_freq(freq_array, freq)]
    U2 = Y[find_freq(freq_array, 2 * freq)]
    U3 = Y[find_freq(freq_array, 3 * freq)]

    k = 100 * np.sqrt((U2**2 + U3**2) / (U1**2 + U2**2 + U3**2))
    print(f"THD = {k:.2f} %")
    return k


def calculate_gain_metrics():
    dummy = np.arange(-1.1, 1.1, 0.1)
    output = fx_nl(dummy, a, b)
    non_zero = dummy != 0
    gain_values = output[non_zero] / dummy[non_zero]
    return np.max(gain_values), np.min(gain_values)


def show_metrics_popup(thd, max_gain, min_gain):
    root = tk.Tk()
    root.withdraw()
    message = f"THD: {thd:.2f} %\nMax gain: {max_gain:.4f}\nMin gain: {min_gain:.4f}"
    messagebox.showinfo("FX_NL Metrics", message)
    root.destroy()


def save_metrics(thd, max_gain, min_gain):
    metrics_file = root_path / "output" / "FX_NL3_metrics.txt"
    with open(metrics_file, 'w', encoding='utf-8') as f:
        f.write("FX_NL Metrics\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"THD: {thd:.2f} %\n")
        f.write(f"Max gain: {max_gain:.4f}\n")
        f.write(f"Min gain: {min_gain:.4f}\n")
    print(f"Saved → {metrics_file}")


def process_audio(a_val, b_val, out_filename):
    _, input_file = wav.read(i_path)
    input_file = input_file / abs(max(input_file))
    output_file = fx_nl(input_file, a_val, b_val)
    wav.write(output_path / out_filename, fs, np.int16(output_file * 32767))
    print(f"Saved → {output_path / out_filename}")


if __name__ == "__main__":
    (root_path / "output").mkdir(parents=True, exist_ok=True)

    plot_transfer_functions(dummy_input, fx_nl(dummy_input, a, b), "Input", "Output")

    thd = calculate_thd()
    max_gain, min_gain = calculate_gain_metrics()

    show_metrics_popup(thd, max_gain, min_gain)
    save_metrics(thd, max_gain, min_gain)

    process_audio(a, b, "spoken_fx_nl_a1,1_b0.wav")

    # second pass with stronger drive
    print("\n--- a=2, b=0 ---")
    a2, b2 = 2, 0

    sine_array = generate_sine(freq)
    non_linear_sine = fx_nl(sine_array, a2, b2)
    Y = np.fft.fft(non_linear_sine)
    N = len(non_linear_sine)
    freq_array = np.fft.fftfreq(N, 1 / fs)
    mask = freq_array > 0
    freq_array = freq_array[mask]
    Y = np.abs(Y[mask])

    def find_freq(f_arr, target):
        return np.argmin(np.abs(f_arr - target))

    U1 = Y[find_freq(freq_array, freq)]
    U2 = Y[find_freq(freq_array, 2 * freq)]
    U3 = Y[find_freq(freq_array, 3 * freq)]
    thd_a2 = 100 * np.sqrt((U2**2 + U3**2) / (U1**2 + U2**2 + U3**2))
    print(f"THD (a=2, b=0) = {thd_a2:.2f} %")

    process_audio(a2, b2, "spoken_fx_nl_a2_b0.wav")

    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo("FX_NL Metrics (a=2, b=0)", f"THD: {thd_a2:.2f} %")
    root.destroy()

    with open(root_path / "output" / "FX_NL3_metrics.txt", 'a', encoding='utf-8') as f:
        f.write("\n" + "=" * 40 + "\n")
        f.write("a=2, b=0\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"THD: {thd_a2:.2f} %\n")

    print(f"Appended to {root_path / 'output' / 'FX_NL3_metrics.txt'}")
