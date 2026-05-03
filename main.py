import matplotlib
matplotlib.use('TkAgg')

import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
import warnings
import subprocess

warnings.filterwarnings("ignore", category=UserWarning, module="matplotlib")

sys.path.append(os.path.join(os.path.dirname(__file__), 'source'))


def run_script(script_name, output_path):
    env = os.environ.copy()
    env['OUTPUT_SUBDIR'] = output_path
    subprocess.run([sys.executable, os.path.join('source', script_name)], env=env)


class AudioAnalysisApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Audio Effect Analysis")
        self.root.geometry("900x600")
        self.root.configure(bg='#2b2b2b')

        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure('Main.TFrame', background='#2b2b2b')
        self.style.configure('Main.TLabel', background='#2b2b2b', foreground='#ffffff', font=('Segoe UI', 10))
        self.style.configure('Title.TLabel', background='#2b2b2b', foreground='#ffffff', font=('Segoe UI', 16, 'bold'))

        self.setup_ui()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, style='Main.TFrame')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)

        title = ttk.Label(main_frame, text="Audio Effect Analysis", style='Title.TLabel')
        title.pack(pady=(0, 30))

        desc = ttk.Label(
            main_frame,
            text=(
                "Analyze and characterize audio effects using frequency response, spectrograms, "
                "and nonlinear transfer functions. Results are saved to output/.\n\n"
                "Check the console for progress updates."
            ),
            style='Main.TLabel',
            wraplength=800,
            justify='center'
        )
        desc.pack(pady=(0, 20))

        btn_frame = ttk.Frame(main_frame, style='Main.TFrame')
        btn_frame.pack(fill='x', pady=(0, 30))

        self.create_btn(btn_frame, "BlackBox Analysis",
                        "Frequency response, spectrograms, and sound tests for the BlackBox filter.",
                        self.run_a)
        self.create_btn(btn_frame, "Nonlinear FX",
                        "Transfer function, gain curve, THD, and audio processing for the sinh-based nonlinear effect.",
                        self.run_b)
        self.create_btn(btn_frame, "Run All", "Runs all analyses.", self.run_all)

        self.status = ttk.Label(main_frame, text="Ready", style='Main.TLabel')
        self.status.pack(pady=(0, 0))

    def create_btn(self, parent, text, desc, command):
        btn_container = ttk.Frame(parent, style='Main.TFrame')
        btn_container.pack(fill='x', pady=8)

        btn = tk.Button(btn_container,
                        text=text,
                        command=command,
                        bg='#4a90e2',
                        fg='#ffffff',
                        font=('Segoe UI', 10, 'bold'),
                        relief='flat',
                        padx=20,
                        pady=10,
                        cursor='hand2')
        btn.pack(fill='x')

        desc_label = ttk.Label(btn_container, text=desc, style='Main.TLabel',
                               foreground='#cccccc', wraplength=800, justify='left')
        desc_label.pack(pady=(8, 0))

        btn.bind('<Enter>', lambda e: btn.configure(bg='#357abd'))
        btn.bind('<Leave>', lambda e: btn.configure(bg='#4a90e2'))

    def run_a(self):
        self.run_scripts(
            ['bb_frequency_response.py', 'bb_spectrogram.py', 'bb_sound_test.py'],
            'blackbox'
        )

    def run_b(self):
        self.run_scripts(['nonlinear_fx.py'], 'nonlinear_fx')

    def run_all(self):
        self.run_a()
        self.run_b()

    def run_scripts(self, scripts, output_subdir):
        self.status.config(text=f"Running {output_subdir} ...")
        self.root.config(cursor='wait')
        self.root.update()
        try:
            for script in scripts:
                run_script(script, output_subdir)
            self.status.config(text=f"{output_subdir} done.")
            self.root.config(cursor='')
        except Exception as e:
            self.status.config(text=f"Error in {output_subdir}")
            self.root.config(cursor='')
            messagebox.showerror("Error", str(e))


def main():
    root = tk.Tk()
    app = AudioAnalysisApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
