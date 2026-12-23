python - <<'PY'
from spectral.io import envi

img = envi.open(
    "data/20241211_1/temp4envi.hdr",
    "data/20241211_1/temp4envi"
)

print("Image dimensions:", img.shape)
print("Data type:", img.dtype)
print("Metadata:", img.metadata)

band = img.read_band(0)

print("First band shape:", band.shape)
print("Minimum:", band.min())
print("Maximum:", band.max())
PY