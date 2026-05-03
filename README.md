# Audio Effect Analysis

A Python tool for analyzing and characterizing audio effects — frequency response measurement, spectrogram visualization, and nonlinear distortion analysis.

## Features

**BlackBox filter analysis**
- Amplitude frequency response via log sweep (20 Hz – 20 kHz)
- Spectrograms of white and pink noise before and after filtering
- Audio tests with a 5 kHz sine tone and sample audio files

**Nonlinear distortion (sinh-based effect)**
- Transfer function and gain curve visualization
- Total harmonic distortion (THD) calculation
- Audio processing with configurable drive parameters

All outputs (plots, audio files, metrics) are saved to `output/`.

## Usage

```bash
pip install -r requirements.txt
python main.py
```

Select an analysis from the GUI, or run the individual scripts in `source/` directly.

## Project structure

```
audio-effect-analysis/
├── main.py                       # GUI launcher
├── source/
│   ├── blackbox.py               # BlackBox filter implementation
│   ├── white_noise.py            # White noise generator
│   ├── pink_noise.py             # Pink noise generator
│   ├── bb_frequency_response.py  # Frequency response analysis
│   ├── bb_spectrogram.py         # Spectrogram analysis
│   ├── bb_sound_test.py          # Sound tests
│   └── nonlinear_fx.py           # Nonlinear effect analysis
├── assets/
│   ├── spoken.wav
│   └── multitrack_mix.wav
└── output/                       # Generated plots and audio (auto-created)
```

## Requirements

- Python 3.9+
- numpy, scipy, matplotlib (see `requirements.txt`)
- tkinter (included with standard Python)
