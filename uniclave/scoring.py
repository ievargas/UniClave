"""Market scoring.

Will handle:
- Converting each metric to a 0-100 percentile among the markets being compared.
- Flipping metrics where lower is better (unemployment, new supply).
- Combining metric scores with user-adjustable weights into one total score.
- Preset weight sets: "Multifamily" and "Student housing".
"""
