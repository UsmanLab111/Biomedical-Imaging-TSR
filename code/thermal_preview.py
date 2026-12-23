import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# 1. Read the dataset
data = np.memmap(
    "data/20241211_1/temp4envi",
    mode="r",
    dtype="<f8",
    shape=(2700, 240, 320)
)

# 2. Extract the first frame
first = data[0]

# 3. Select region of interest (ROI)
roi = data[:, 120:140, 150:170]

# 4. Calculate mean value across time
series = roi.mean(axis=(1, 2))

# 5. Create figure
fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(14, 5)
)

# Original infrared image
im = ax1.imshow(first, cmap="inferno")

# Highlight selected ROI
rect = Rectangle(
    (150, 120),
    20, 20,
    linewidth=2,
    edgecolor="cyan",
    facecolor="none"
)

ax1.add_patch(rect)

ax1.set_title("Original IR Image - Frame 0")
ax1.set_xlabel("Column")
ax1.set_ylabel("Row")

fig.colorbar(im, ax=ax1, label="Pixel value")

# Temporal thermal response
ax2.plot(series, color="darkred", linewidth=1.5)

ax2.set_title("Temporal Thermal Response of ROI")
ax2.set_xlabel("Frame index")
ax2.set_ylabel("Mean thermal pixel value")
ax2.grid(alpha=0.3)

# Save figure
plt.tight_layout()

plt.savefig(
    "figures/thermal_preview.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

##### Professor's code (class) 
from pathlib import Path 
import numpy as np 
import matplotlib.pyplot as plt 

# ax1.add_patch(roi_box)
path = Path("data/20241211_1/temp4envi") 
data = np.memmap(path, mode="r", dtype="<f8", 
shape=(2700, 240, 320)) 
first = data[0] 
series = data[:, 120:140, 150:170].mean(axis=(1, 2)) 
print(data.shape, round(first.min(), 4), round(first.max(), 4)) 
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3)) 
im = ax1.imshow(first, cmap="inferno") 
ax1.set(title="Frame 0", xlabel="Column", ylabel="Row") 
fig.colorbar(im, ax=ax1, label="Pixel value") 
ax2.plot(series) 
ax2.set(xlabel="Frame index", ylabel="Mean pixel value") 
fig.tight_layout() 
plt.show() 


### class code fix
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# 1. Load the dataset
path = Path("data/20241211_1/temp4envi")

data = np.memmap(
    path,
    mode="r",
    dtype="<f8",
    shape=(2700, 240, 320)
)

# 2. Extract the first frame and ROI
first = data[0]

series = data[:, 120:140, 150:170].mean(axis=(1, 2))

print(data.shape, round(first.min(), 4), round(first.max(), 4))

# 3. Create the figure
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 3))

# 4. Display the original infrared image
im = ax1.imshow(first, cmap="inferno")

# 5. Add the ROI rectangle
roi_box = Rectangle(
    (149.5, 119.5),
    20,
    20,
    linewidth=2,
    edgecolor="cyan",
    facecolor="none"
)

ax1.add_patch(roi_box)

ax1.set(title="Frame 0", xlabel="Column", ylabel="Row")

fig.colorbar(im, ax=ax1, label="Pixel value")

# 6. Plot the temporal response
ax2.plot(series)

ax2.set(
    xlabel="Frame index",
    ylabel="Mean pixel value"
)

fig.tight_layout()

plt.show()