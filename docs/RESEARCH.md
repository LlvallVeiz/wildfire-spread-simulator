# Research notes

## What this project is (and is not)

An educational, seeded cellular simulator. It borrows *concepts* — wind
drives spread direction, dry fuel ignites more easily, slope accelerates
uphill spread, fuel-free strips (firebreaks) stop spread — from the wildland
fire modelling literature. It is **not** calibrated against observed fires
and must not be used for operational prediction, evacuation, or suppression
decisions. Real systems (FARSITE, FlamMap, WRF-Fire) use validated fuel
models, weather streams, terrain data and physics this toy model omits.

## Model summary

- Grid of 30 m cells, 10-minute steps, states unburned / burning / burned /
  firebreak. Burning cells try to ignite their 8 neighbours.
- Ignition probability per attempt:
  `p = base * fuel_factor * exp(-2*moisture) * wind_factor * slope_factor / distance`,
  clipped to [0, 0.95]. Wind boosts downwind spread asymmetrically
  (flame tilt / pre-heating intuition); slope boosts uphill spread.
- Fuel and moisture maps are smoothed synthetic random fields (seeded), not
  Scott & Burgan fuel classes or measured moisture.

## References

- Rothermel, R. C. (1972). *A mathematical model for predicting fire spread
  in wildland fuels.* USDA Forest Service Research Paper INT-115.
  https://www.fs.usda.gov/research/treesearch/32533
- Finney, M. A. (1998). *FARSITE: Fire Area Simulator — model development
  and evaluation.* USDA Forest Service Research Paper RMRS-RP-4.
  https://www.fs.usda.gov/research/treesearch/23431
- Sullivan, A. L. (2009). Wildland surface fire spread modelling,
  1990–2007. 1: Physical and quasi-physical models. *International Journal
  of Wildland Fire*, 18(4), 349–368. https://doi.org/10.1071/WF06143
- Scott, J. H., & Burgan, R. E. (2005). *Standard fire behavior fuel models:
  a comprehensive set for use with Rothermel's surface fire spread model.*
  USDA Forest Service General Technical Report RMRS-GTR-153.
  https://www.fs.usda.gov/research/treesearch/9521
- Albini, F. A. (1976). *Estimating wildfire behavior and effects.* USDA
  Forest Service General Technical Report INT-30.
  https://www.fs.usda.gov/research/treesearch/29575
