import numpy as np
from pathlib import Path
from blackbox import blackbox
from scipy.io.wavfile import read, write


def test_blackbox_sound():
    fs = 44100

    root_path = Path(__file__).parent.parent.resolve()
    output_path = root_path / "output"
    input_path = root_path / "assets"

    input_path.mkdir(parents=True, exist_ok=True)
    output_path.mkdir(parents=True, exist_ok=True)

    # 5 kHz sine test
    duration = 2.0
    t = np.linspace(0, duration, int(fs * duration), endpoint=False)
    sine_5k = np.sin(2 * np.pi * 5000 * t)
    sine_5k_out = blackbox(sine_5k, fs)

    sine_scale = np.max(np.abs(sine_5k)) or 1.0
    attenuation_5k_db = 20 * np.log10((np.max(np.abs(sine_5k_out)) + 1e-12) / (sine_scale + 1e-12))
    print(f"5 kHz sine → attenuation: {attenuation_5k_db:.2f} dB")

    # multitrack mix
    wav_path = input_path / 'multitrack_mix.wav'
    if not wav_path.exists():
        raise FileNotFoundError(f"File not found: {wav_path}")

    fs2, audio = read(wav_path)
    audio = audio.astype(float)
    if audio.ndim > 1:
        audio = np.mean(audio, axis=1)

    y = blackbox(audio, fs2)
    scale = np.max(np.abs(audio)) or 1.0
    attenuation_db = 20 * np.log10((np.max(np.abs(y)) + 1e-12) / (scale + 1e-12))
    print(f"Multitrack mix → attenuation: {attenuation_db:.2f} dB")

    write(output_path / 'multitrack_mix_bb.wav', fs2, (y / scale * 32767).astype(np.int16))
    print(f"Saved → {output_path / 'multitrack_mix_bb.wav'}")

    # spoken audio
    spoken_path = input_path / 'spoken.wav'
    if not spoken_path.exists():
        raise FileNotFoundError(f"File not found: {spoken_path}")

    fs3, spoken_audio = read(spoken_path)
    spoken_audio = spoken_audio.astype(float)
    if spoken_audio.ndim > 1:
        spoken_audio = np.mean(spoken_audio, axis=1)

    spoken_y = blackbox(spoken_audio, fs3)
    spoken_scale = np.max(np.abs(spoken_audio)) or 1.0
    spoken_attenuation_db = 20 * np.log10((np.max(np.abs(spoken_y)) + 1e-12) / (spoken_scale + 1e-12))
    print(f"Spoken audio → attenuation: {spoken_attenuation_db:.2f} dB")

    write(output_path / 'spoken_bb.wav', fs3, (spoken_y / spoken_scale * 32767).astype(np.int16))
    print(f"Saved → {output_path / 'spoken_bb.wav'}")


if __name__ == "__main__":
    test_blackbox_sound()
