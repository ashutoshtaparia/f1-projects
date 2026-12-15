# Project 6: Ballast Optimization | Mass Distribution

## Objective

This project investigates how ballast placement affects the static mass distribution of a Formula 1 style car. The car is modelled at a total mass of 798 kg, and the ballast position is solved so that front axle load stays inside the 44.5% to 46.0% window. The aim is to find the exact range of ballast positions that satisfies that window and to explain what the result means for vehicle balance.

## Master file

The single master file for this project is `ballast.py`. Python was chosen because the algebra is exact, the checks are visible in the code, and anyone can reproduce the table and figure by running the script.

## Method

The front axle is used as the datum and is defined as 0 mm. All longitudinal positions are measured rearward from the front axle in millimetres, so a negative position means a component centroid sits ahead of the front axle. The wheelbase is fixed at 3600 mm, which is the published maximum for the car specification used here and keeps the wheelbase, total mass and distribution window as one coherent package. Published specification data lists 798 kg overall weight, a 3600 mm maximum wheelbase and weight distribution between 44.5% and 46.0%. [Aston Martin AMR24 specifications](https://www.astonmartinf1.com/en-GB/AMR24)

The fixed car is built from lumped component masses. The driver, seat and kit are modelled at 80 kg, matching the minimum counted mass for that package in the 798 kg specification. [Formula 1 car mass reference](https://howheavy.net/how-heavy-is/formula-1-car/) The power unit is modelled at 151 kg, matching its published minimum mass including the engine, turbocharger, MGU-H, MGU-K, energy store and control electronics. [Formula 1 engineering reference](https://www.borntoengineer.com/the-engineering-behind-formula-1) All other component masses and all component positions are transparent modelling assumptions, not data from a specific team.

The fixed components total 750.0 kg. Ballast mass is therefore 48.0 kg, which brings the complete car to exactly 798.0 kg. Centre of gravity position is calculated from the sum of component moments divided by total mass. Front axle load percentage is calculated from the lever rule using wheelbase and centre of gravity position. Ballast position is then solved directly for 44.5%, 45.25% and 46.0% front axle load, and each solved position is substituted back into the balance equations as a verification check.

## Results

| Case | Front axle load | Rear axle load | Front load | Rear load | CoG position | Ballast position |
|---|---:|---:|---:|---:|---:|---:|
| Rear-biased edge | 44.50% | 55.50% | 355.11 kg | 442.89 kg | 1998.0 mm | 1707.4 mm |
| Mid-window | 45.25% | 54.75% | 361.10 kg | 436.90 kg | 1971.0 mm | 1258.5 mm |
| Front-biased edge | 46.00% | 54.00% | 367.08 kg | 430.92 kg | 1944.0 mm | 809.6 mm |

All positions in the table are measured from the front axle datum. The full machine-readable results are saved in [table-three-cases.csv](results/table-three-cases.csv).

![Allowable ballast position range](results/figure-1-ballast-range.png)

The first-guess ballast position at mid-wheelbase gave 44.35% front axle load, which was just below the allowed window. Moving the ballast forward increased front axle load, which confirmed that the model responds in the correct physical direction. Across the full allowed window, the centre of gravity moves by only 54.0 mm, while the ballast itself must move by 897.7 mm. That difference exists because the 48.0 kg ballast is small compared with the 798.0 kg complete car, so it needs a long lever arm to shift the overall balance.

## Dynamic notes

Turn-in: Expected, not calculated: the front-biased case should give the front tyres more static load to work with, which would be expected to help initial turn-in and front-end response. The rear-biased case would be expected to feel more stable but less eager to rotate, with a greater tendency towards understeer if the front tyres cannot generate enough lateral force.

Traction: Expected, not calculated: the rear-biased case should place more static load over the driven rear axle, which would be expected to help traction when accelerating out of slower corners. The front-biased case leaves less static load at the rear, so rear traction would be expected to become the tighter constraint, especially when the driver applies power early.

Tyre use: Expected, not calculated: the front-biased case would be expected to work the front tyres harder and increase their wear and temperature sensitivity over a stint. The rear-biased case would be expected to shift more of that burden to the rear tyres, while the mid-window case offers the most balanced starting point before circuit-specific setup work begins.

## Limitation

This is a static longitudinal model only. It does not calculate aerodynamic load, suspension behaviour, tyre grip, tyre wear, braking stability, acceleration load transfer or cornering balance. Component masses are lumped and component positions are estimated centroids, so the results describe this transparent model rather than a specific team car. The ballast is treated as a single point mass, and real packaging limits, vertical centre of gravity height and available floor space are not modelled. Fuel load is excluded, so the result applies to the car at the modelled 798.0 kg condition.

## Conclusion

For this model, the allowable ballast position range is **809.6 mm to 1707.4 mm from the front axle**. The mid-window position is 1258.5 mm from the front axle. Any ballast position inside that range keeps static front axle load inside the 44.5% to 46.0% window, subject to the assumptions and limitations stated above.

## How to run

Run the master file from this project folder with `py ballast.py` on Windows. The script prints the component table, mass checks, first-guess balance, solved ballast positions and verification checks. It also regenerates the results table and figure in the `results` folder.
