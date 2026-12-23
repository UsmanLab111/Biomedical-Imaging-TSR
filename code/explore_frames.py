from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Load the first 2700 frames
path = Path("data/20241211_1/temp4envi")

data = np.memmap(
    path,
    mode="r",
    dtype="<f8",
    shape=(2700, 240, 320)
)

# Select 12 representative frames
frames = np.linspace(0, 2699, 12, dtype=int)

# Use a consistent colour scale
vmin = np.min(data[frames])
vmax = np.max(data[frames])

# Create subplots
fig, axes = plt.subplots(
    3, 4,
    figsize=(16, 10),
    constrained_layout=True
)

for ax, frame in zip(axes.flat, frames):

    im = ax.imshow(
        data[frame],
        cmap="inferno",
        vmin=vmin,
        vmax=vmax
    )

    ax.set_title(f"Frame {frame}")
    ax.axis("off")

fig.colorbar(
    im,
    ax=axes.ravel().tolist(),
    label="Thermal pixel value"
)

plt.show()
