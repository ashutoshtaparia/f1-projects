# Project 7: Vehicle Physics Foundations: Weight Distribution and Load Transfer

## Objective

The objective of this project was to understand how the weight of a Formula 1 car is distributed between its axles and wheels, and how that distribution changes under braking and cornering. I wanted to answer three questions. What is the static weight distribution of the car? How much load transfers to the front axle under braking? How much load transfers to the outside wheels in a corner?

## Method

I built the model in a spreadsheet first, so that every formula could be seen and checked cell by cell. I then rebuilt the same model independently in Python and compared the two. The spreadsheet and the Python script agree apart from rounding, and the Python script exports the result tables and figures so the work can be reproduced.

The car used here is the same baseline car from my ballast optimisation project. Its total mass is 798 kg, its wheelbase is 3600 mm, and its centre of gravity is 1971.0 mm behind the front axle. The front axle is used as the datum, and all longitudinal positions are measured rearward from it.

Three values had to be assumed because they are not published for a real car. The centre of gravity height was taken as 300 mm, based on published estimates of roughly 250 to 310 mm. One representative track width of 1600 mm was used for both axles. The roll-stiffness distribution was assumed to be 55% front and 45% rear. These assumptions are written into both the spreadsheet and the Python script, rather than being hidden inside the formulas.

Static axle loads were found by taking moments about each axle. Braking load transfer was calculated from total mass multiplied by braking deceleration in g, multiplied by centre of gravity height, and divided by wheelbase. Cornering load transfer was calculated in the same way, except that track width was used instead of wheelbase. The cornering transfer was then split between the front and rear axles using the assumed roll-stiffness shares. All loads are reported in kg-equivalent load, which means the mass whose weight would produce the same vertical force.

## Result

At rest, the front axle carries 361.1 kg, which is 45.25% of the car, and the rear axle carries 436.9 kg, which is 54.75% of the car. The car is therefore rear-biased because its centre of gravity sits closer to the rear axle. Each front wheel carries 180.5 kg at rest, and each rear wheel carries 218.5 kg. This result also recovers the mid-window case from my ballast optimisation project, which was used as a check on the spreadsheet.

Under braking, load transfers steadily from the rear axle to the front axle. At 5.0 g braking, 332.5 kg of load has transferred to the front axle. The front axle load rises to 693.6 kg, or 86.92% of the car, while the rear axle load falls to 104.4 kg. The rear axle remains loaded across the full sweep, but it becomes very light at high deceleration. This shows why the front brakes and front tyres do most of the work in a heavy braking zone.

![Longitudinal load transfer under braking](results/figure-1-braking-loads.png)

In cornering, load transfers from the inside wheels to the outside wheels. At 4.0 g lateral acceleration, the model transfers 598.5 kg in total, split into 329.2 kg at the front axle and 269.3 kg at the rear axle. The front outside wheel rises to 509.7 kg and the rear outside wheel rises to 487.8 kg. The front inside wheel reaches zero load at about 2.19 g, and the rear inside wheel reaches zero load at about 3.24 g. The front inside wheel unloads first because it starts with less static load and receives the larger share of lateral transfer.

![Lateral load transfer in cornering](results/figure-2-cornering-loads.png)

Every braking row and every cornering row sums back to the full car mass of 798.0 kg. The 0 g rows also return the static axle and wheel loads, which gives both sweeps a built-in starting check.

## Limitation

This is a basic steady-state model, so it has clear limits. Aerodynamic downforce is not included, and that is the biggest limitation because downforce adds a large vertical load to a real Formula 1 car at speed. For that reason, the negative inside-wheel values beyond the unloading points are not physical tyre loads. They only show where this simplified model predicts that the inside wheel would unload completely if downforce were absent.

The model also does not include roll-centre geometry, unsprung mass, suspension movement, tyre deflection, fuel burn, or combined braking and cornering. The centre of gravity height, track width and roll-stiffness split are stated assumptions, so the transfer values would change if those inputs changed. Load transfer is directly proportional to centre of gravity height, so using 250 mm instead of 300 mm would make every transfer value about 17% smaller.

The results achieved are hence a checked static weight distribution, a braking sweep from 0 to 5.0 g, a cornering sweep from 0 to 4.0 g, and a clear view of how quickly load moves around the car when the centre of gravity sits above the road.
