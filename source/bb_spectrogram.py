import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from white_noise import white_noise
from pink_noise import pink_noise
from blackbox import blackbox

root_path = Path(__file__).parent.parent.resolve()
output_path = root_path / "output"

samplerate = 44100
window_size = 4096
hop_size = 512
duration = 5


def plot_spectrogram(signal, title, filename, samplerate, window_size, hop_size, ref_magnitude):
    frequency = np.fft.rfftfreq(window_size, 1 / samplerate)
    level = []
    for start in range(0, len(signal) - window_size, hop_size):
        window = signal[start:start + window_size]
        window = window * np.hanning(window_size)
        fft = np.fft.rfft(window)
        magnitude = np.abs(fft)
        db = 20 * np.log10((magnitude + 1e-12) / ref_magnitude)
        level.append(db)
    level = np.array(level).T

    plt.figure(figsize=(10, 6))
    im = plt.imshow(level, origin='lower', aspect='auto',
                    extent=[0, len(signal) / samplerate, frequency[0], frequency[-1]],
                    cmap='inferno', vmin=-100, vmax=0)
    plt.colorbar(im, label='Level [dBFS]')
    plt.xlabel('Time [s]')
    plt.ylabel('Frequency [Hz]')
    plt.title(title)
    plt.yscale('log')
    plt.ylim(20, samplerate / 2)
    ticks = [20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000]
    plt.yticks(ticks, labels=[str(t) for t in ticks])
    png = output_path / filename
    plt.savefig(png, dpi=300)
    plt.show()
    print(f"Saved → {png}")
    plt.close()


def main():
    white = white_noise(samplerate, duration)
    pink = pink_noise(samplerate * duration)

    # scale pink noise to match white noise RMS before comparing
    white_rms = np.sqrt(np.mean(white**2))
    pink_rms = np.sqrt(np.mean(pink**2))
    if pink_rms > 0:
        pink = pink * (white_rms / pink_rms)

    ref_max = np.max(np.abs(white))
    white_norm = white / ref_max
    pink_norm = pink / ref_max
    white_bb_norm = blackbox(white, samplerate) / ref_max
    pink_bb_norm = blackbox(pink, samplerate) / ref_max

    ref_fft = np.fft.rfft(white_norm)
    ref_magnitude = np.max(np.abs(ref_fft))

    plot_spectrogram(white_norm, 'White Noise (original)', 'white_noise_original_spectrogram.png',
                     samplerate, window_size, hop_size, ref_magnitude)
    plot_spectrogram(pink_norm, 'Pink Noise (original)', 'pink_noise_original_spectrogram.png',
                     samplerate, window_size, hop_size, ref_magnitude)
    plot_spectrogram(white_bb_norm, 'White Noise → BlackBox', 'white_noise_processed_spectrogram.png',
                     samplerate, window_size, hop_size, ref_magnitude)
    plot_spectrogram(pink_bb_norm, 'Pink Noise → BlackBox', 'pink_noise_processed_spectrogram.png',
                     samplerate, window_size, hop_size, ref_magnitude)


if __name__ == '__main__':
    main()
