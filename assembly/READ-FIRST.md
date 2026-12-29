# Prototype review only

The outline is 96 × 96 mm centerline. The job file reports 96.05 mm including the edge stroke. Confirm the cutter follows the centerline. Proposed board thickness is 1.6 mm. Layer order is front signals, ground, 3.3 V and back signals. Copper thickness and dielectric stack require vendor confirmation. No mechanical hole pattern is frozen.

Use SMD.csv for the 79 front placements and Headers.csv for 15 through-hole parts. position.csv combines both. All positions are in mm from the board origin with negative Y down the board. Confirm vendor rotation convention, pin one and stencil alignment. R18 is excluded. J3 through J8 represent headers only. Verify six external converters and their harnesses separately. Never substitute a purchasing BOM based only on footprint and nominal value.

Do not send these review plots for manufacture until the review gates in REVIEW.md have been closed.
