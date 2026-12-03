"""Assignment 1: Load and inspect one GR1D data file.

Scientific goal
---------------
Learn what is inside the central-density time series for the control model.

Python goal
-----------
Practice Path objects, NumPy arrays, indexing, len(), min(), and max().

Instructions
------------
1. Replace every ? with Python code or text. A note on that line tells you
   what belongs there.
2. Run this file from a terminal with:

       python 01_load_and_inspect.py

3. Do not change anything inside the data directory.
4. When the script works, answer the questions at the bottom of this file.

Data format
-----------
rho_c_t.dat has two columns:

    column 0: absolute simulation time in seconds
    column 1: central density in grams per cubic centimeter
"""

from pathlib import Path

import numpy as np


# This finds the project directory even if the script is run from somewhere else.
PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_DIR / "data"


# Hint: look at the directory names inside data/.
# The control has neither rotation nor turbulence.
MODEL_NAME = "?"  # Replace ? with the control model's directory name.


RUN_NAME = "?"  # Replace ? with the first run directory's name.
FILE_NAME = "?"  # Replace ? with the central-density filename.


file_path = DATA_DIR / MODEL_NAME / RUN_NAME / FILE_NAME

print(f"Reading: {file_path}")

if not file_path.exists():
    raise FileNotFoundError(
        "The selected file does not exist. Check MODEL_NAME, RUN_NAME, and FILE_NAME."
    )


# Hint: the function name begins with "load" and ends with "txt".
data = np.?(file_path)  # Replace ? with NumPy's text-file loading function.


print("\nFirst five rows:")
print(data[:5])
print(f"\nArray shape: {data.shape}")


# NumPy counts columns starting with 0.
time_s = data[:, ?]  # Replace ? with the time column number.
central_density_g_cm3 = data[:, ?]  # Replace ? with the density column number.


# Hint: use Python's built-in function whose name means "length."
number_of_samples = ?(time_s)  # Replace ? with Python's length function.


# Use NumPy functions so the pattern can be reused in later assignments.
minimum_time_s = np.?(time_s)  # Replace ? with NumPy's minimum function.
maximum_time_s = np.?(time_s)  # Replace ? with NumPy's maximum function.
minimum_density_g_cm3 = np.?(central_density_g_cm3)  # Use the minimum function.
maximum_density_g_cm3 = np.?(central_density_g_cm3)  # Use the maximum function.


print("\nSummary")
print("-------")
print(f"Number of samples: {number_of_samples}")
print(f"Time range: {minimum_time_s:.6f} to {maximum_time_s:.6f} s")
print(
    "Central-density range: "
    f"{minimum_density_g_cm3:.4e} to {maximum_density_g_cm3:.4e} g/cm^3"
)


# Self-check values are approximate because printed output is rounded.
expected_samples = 7898
expected_final_time_s = 0.6782743201

print("\nSelf-check")
print("----------")
print(f"Sample count correct? {number_of_samples == expected_samples}")
print(
    "Final time close to expected? "
    f"{np.isclose(maximum_time_s, expected_final_time_s)}"
)


# Questions to answer in your research notes:
#
# 1. What does one row of this file represent?
# 2. Why is central density measured in g/cm^3 rather than grams?
# 3. By approximately what factor does the maximum density exceed the minimum?
#    Hint: divide the maximum by the minimum.
# 4. Does this file alone tell you when core bounce occurred? Why or why not?
# 5. The maximum central density is near the end of this run segment. What
#    additional evidence would you want before calling that moment black-hole
#    formation?
