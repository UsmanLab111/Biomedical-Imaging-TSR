#!/usr/bin/env python3

"""
Background-referenced thermal analysis.

Objectives:
1. Investigate common thermal trends.
2. Calculate forearm-background differences.
3. Identify potential physiological transitions.
4. Export figures and numerical results.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from scipy.signal import savgol_filter, find_peaks

# ==================================================
# 1. Project configuration
# ==================================================

BASE = Path(__file__).resolve().parent.parent

FIGURES_DIR = BASE / "figures"
RESULTS_DIR = BASE / "results"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

INPUT_FILE = RESULTS_DIR / "forearm_ROI_temporal_profiles.csv"

# ==================================================
# 2. Load temporal profiles
# ==================================================

df = pd.read_csv(INPUT_FILE)

frames = df["Frame_Index"].to_numpy()

background = df["D: Background"].to_numpy()

forearm_columns = [
    "A: Upper forearm",
    "B: Middle forearm",
    "C: Lower forearm"
]

# ==================================================
# 3. Background referencing
# ==================================================

corrected = pd.DataFrame({
    "Frame_Index": frames
})

for column in forearm_columns:

    corrected[column] = (
        df[column].to_numpy() - background
    )

corrected["Forearm_Mean"] = corrected[
    forearm_columns
].mean(axis=1)

# ==================================================
# 4. Signal smoothing
# ==================================================

signal = corrected["Forearm_Mean"].to_numpy()

smoothed = savgol_filter(
    signal,
    window_length=31,
    polyorder=3
)

gradient = np.gradient(smoothed)

corrected["Smoothed_Forearm_Mean"] = smoothed
corrected["Gradient"] = gradient

# ==================================================
# 5. Identify candidate thermal transitions
# ==================================================

peaks, properties = find_peaks(
    gradient,
    distance=100,
    prominence=np.std(gradient)
)

ranked_peaks = peaks[
    np.argsort(gradient[peaks])[::-1]
]

candidates = pd.DataFrame({
    "Candidate_Frame": frames[ranked_peaks],
    "Gradient": gradient[ranked_peaks],
    "Corrected_Mean": signal[ranked_peaks]
})

# ==================================================
# 6. Export numerical results
# ==================================================

corrected.to_csv(
    RESULTS_DIR / "background_corrected_profiles.csv",
    index=False
)

candidates.to_csv(
    RESULTS_DIR / "corrected_release_candidates.csv",
    index=False
)

# ==================================================
# 7. Visualization
# ==================================================

fig, axes = plt.subplots(
    3, 1,
    figsize=(15, 12),
    sharex=True
)

# Panel A: Original signals

axes[0].plot(
    frames,
    df["Forearm_Mean"],
    label="Forearm mean"
)

axes[0].plot(
    frames,
    background,
    label="Background"
)

axes[0].set_title("A. Original Thermal Profiles")
axes[0].set_ylabel("Mean pixel value")
axes[0].legend()

# Panel B: Background-referenced profiles

for column in forearm_columns:

    axes[1].plot(
        frames,
        corrected[column],
        label=column,
        alpha=0.7
    )

axes[1].plot(
    frames,
    smoothed,
    color="black",
    linewidth=2,
    label="Smoothed forearm mean"
)

axes[1].set_title(
    "B. Background-Referenced Forearm Profiles"
)

axes[1].set_ylabel("Forearm − Background")
axes[1].legend()

# Panel C: Temporal gradient

axes[2].plot(
    frames,
    gradient,
    color="steelblue"
)

axes[2].scatter(
    frames[ranked_peaks[:10]],
    gradient[ranked_peaks[:10]],
    color="red",
    label="Candidate transitions"
)

for peak in ranked_peaks[:10]:

    axes[2].annotate(
        str(frames[peak]),
        (frames[peak], gradient[peak]),
        xytext=(4, 8),
        textcoords="offset points"
    )

axes[2].axhline(
    0,
    color="gray",
    linestyle="--"
)

axes[2].set_title(
    "C. Gradient of Background-Referenced Signal"
)

axes[2].set_ylabel("Change per frame")
axes[2].set_xlabel("Frame index")
axes[2].legend()

for ax in axes:
    ax.grid(alpha=0.2)

fig.tight_layout()

fig.savefig(
    FIGURES_DIR / "11_background_corrected_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# ==================================================
# 8. Execution summary
# ==================================================

print("=" * 60)
print("BACKGROUND-REFERENCED THERMAL ANALYSIS")
print("=" * 60)

print("Frames analyzed:", len(frames))

print("\nPotential transition candidates:")

print(candidates.head(10).to_string(index=False))

print("\nAnalysis completed successfully.")
