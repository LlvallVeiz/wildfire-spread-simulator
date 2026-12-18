# Wildfire spread simulation report

> Educational simplified model inspired by Rothermel/FARSITE concepts. Not calibrated; not for operational fire prediction.

| Scenario | Area (ha) | Perimeter (m) | Max spread (m) | ROS (m/min) | Risk |
|---|---:|---:|---:|---:|---|
| calm | 96.48 | 8460.0 | 692.6 | 2.47 | moderate |
| windy | 142.38 | 7380.0 | 976.7 | 3.49 | high |
| dry-windy | 199.71 | 7740.0 | 1083.7 | 3.87 | high |
| firebreak | 58.77 | 4980.0 | 692.6 | 2.47 | moderate |

## Notes

- Area counts burning + burned cells at the final step.
- ROS = farthest burned cell from ignition / elapsed time.
- Same seed + same config reproduces the same result.
