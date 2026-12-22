# Forest loss along an Appalachian corridor

A wide outer ring can contain the most lost forest and still have the lowest loss rate. This exercise compares forest loss in three non-overlapping bands along a simulated corridor inspired by work in Pennsylvania and West Virginia.

| Band | Forest at start | Lost | Loss rate |
| --- | ---: | ---: | ---: |
| 0 to 1 km | 0.54 ha | 0.27 ha | 50.0% |
| 1 to 5 km | 1.08 ha | 0.36 ha | 33.3% |
| 5 to 10 km | 2.25 ha | 0.45 ha | 20.0% |

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python gradient.py
python gradient.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](gradient.py) · [Tests](test_gradient.py)

## How it works

Use a polyline and equal-area pixel centers in EPSG:5070. Each sample stores x, y, forest at baseline and either a first loss year or null. The closest point on each segment defines distance. Band limits of 1, 5 and 10 km include the outer edge and exclude the previous band. A year contributes once. Divide lost area by baseline forest area in each band.

## Interpretation and limits

This public dataset demonstrates the 2001 to 2024 analysis design. It contains no measured regional loss. The code enumerates segments for clarity. Use spatial indexing or a distance raster for large scenes. Distance alone cannot explain why trees disappeared.

Author · Cedric Singa
