# Biomedical Imaging: Thermographic Signal Reconstruction (TSR)

## Overview

This project investigates thermographic signal reconstruction
for the visualization and quantitative analysis of infrared
forearm thermal images.

## Objectives

- Import and visualize ENVI-format thermal imaging data.
- Investigate potential cuff-release events.
- Extract a 100-frame thermal sequence.
- Perform pixel-wise log-log transformation.
- Apply polynomial fitting.
- Generate first and second logarithmic derivative images.
- Quantify image contrast using CNR.

## Experimental Dataset

- Image dimensions: 320 x 240 pixels
- Total analyzed frames: 2700
- Data format: ENVI Standard
- Thermal signal reconstruction: Fifth-order polynomial fitting

## Software

- Python
- NumPy
- Pandas
- Matplotlib
- SciPy
- Jupyter Notebook
- Fiji (ImageJ)
- WSL2

## Data Availability

The original experimental data are not included in this
repository. Access requires permission from the data owner.

## Limitations

The precise cuff-release frame requires experimental confirmation.
The current TSR analysis uses a provisional thermal sequence.
