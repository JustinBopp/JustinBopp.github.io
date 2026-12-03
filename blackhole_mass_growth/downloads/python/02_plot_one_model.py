"""Assignment 2: Plot central density and shock radius for one model.

Scientific goal
---------------
Visualize how the center and shock evolve during the control simulation.

Python goal
-----------
Practice writing a function, loading two files, converting units, using
Matplotlib axes, and saving a figure.

Instructions
------------
1. Complete Assignment 1 first.
2. Replace every ? with Python code. A note on that line tells you what
   belongs there.
3. Run this file with:

       python 02_plot_one_model.py

4. A successful run creates figures/02_control_density_and_shock.png.

For now, use only the first run segment and absolute simulation time. A later
assignment will combine restart segments and convert to time after bounce.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_DIR / "data"
FIGURES_DIR = PROJECT_DIR / "figures"


# Hint: Path.mkdir has an option named exist_ok.
FIGURES_DIR.mkdir(exist_ok=?)  # Replace ? with True or False to allow an existing directory.


# This matches the public folder name used by the website's control-model download.
MODEL_NAME = "turb0spin0"
RUN_DIR = DATA_DIR / MODEL_NAME / "run"


def load_two_column_file(file_path):
    """Return a two-column text file as a NumPy array."""

    if not file_path.exists():
        raise FileNotFoundError(f"Could not find {file_path}")

    return np.?(file_path)  # Replace ? with the NumPy function used in Assignment 1.


density_data = load_two_column_file(RUN_DIR / "rho_c_t.dat")
shock_data = load_two_column_file(RUN_DIR / "shock_radius_t.dat")


density_time_s = density_data[:, ?]  # Replace ? with the time column number.
central_density_g_cm3 = density_data[:, ?]  # Replace ? with the density column number.

shock_time_s = shock_data[:, ?]  # Replace ? with the time column number.
shock_radius_cm = shock_data[:, ?]  # Replace ? with the shock-radius column number.


# Physics reminder: 1 km = 100,000 cm = 1e5 cm.
shock_radius_km = shock_radius_cm / ?  # Replace ? with the number of centimeters in 1 km.


# Hint: the Matplotlib function is called subplots.
figure, axes = plt.?(2, 1, figsize=(9, 8), sharex=True)  # Replace ? with the plotting function.


# Top panel: central density
axes[0].?(  # Replace ? with the method that draws a line plot.
    density_time_s,
    central_density_g_cm3,
    color="darkred",
    linewidth=1.5,
)
axes[0].set_ylabel(r"Central density [g cm$^{-3}$]")
axes[0].set_yscale("log")
axes[0].set_title("Control model: no rotation and no turbulence")
axes[0].grid(alpha=0.25)


# Bottom panel: shock radius
axes[1].?(  # Replace ? with the method that draws a line plot.
    shock_time_s,
    shock_radius_km,
    color="navy",
    linewidth=1.5,
)
axes[1].set_xlabel("Absolute simulation time [s]")
axes[1].set_ylabel("Shock radius [km]")
axes[1].grid(alpha=0.25)


# The function name contains the words "tight" and "layout."
figure.?()  # Replace ? with the method that improves the layout.


output_path = FIGURES_DIR / "02_control_density_and_shock.png"


figure.?(output_path, dpi=150)  # Replace ? with the method that saves a figure.

print(f"Saved figure to: {output_path}")


# Close the figure so repeated runs do not leave old figures in memory.
plt.close(figure)


# Self-checks
assert len(density_time_s) == 7898, "Unexpected density sample count."
assert len(shock_time_s) == 4163, "Unexpected shock-radius sample count."
assert np.max(shock_radius_km) > 100.0, "Check the cm-to-km conversion."
assert output_path.exists(), "The figure was not saved."

print("All self-checks passed.")


# Questions to answer in your research notes:
#
# 1. Why does the shock-radius file begin later than the density file?
# 2. At approximately what absolute time does the shock reach its largest
#    radius in this run segment?
# 3. Does the shock radius increase continuously? Describe what you see.
# 4. What happens to central density late in the simulation?
# 5. Why is a logarithmic y-axis useful for central density?
# 6. Why should we eventually replace absolute time with time after bounce?
