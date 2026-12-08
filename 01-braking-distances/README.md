# Project 1 — Calculate F1 Braking Distances

## Objective
To see how far a Formula 1 car travels while breaking. The speed taken to break starts from 300 km/hr and the braking distance changes are also calculated with change in speed and deceleration.

## Method
I built a calculator in Excel (braking-distances.xlsx) and one in Python too (calculator.py). 

Both these versions use the formula d = v²/2a, where d is breaking distance (in meters), v is the starting speed (meters per second, m/s) and a is constant deceleration (meters per second squared, m/s²)

I tested four speeds that were 100, 200, 300 and 350, all in km/hr and sex decelerations from 1g to 6g. Appropriate speed conversion was made from km/hr to m/s by dividing the speed by 3.6. Similarly deceleration were converted to m/s² from g by multiplying by 9.81.

The calculator built in Excel and Python both give the same answers for all values in all conditions. 

## Result
At 300 km/hr 5g being the deceleration, the car travels a distance of 70.8 m and takes 1.7 s to stop. We call it the constant-deceleration model. 

The deceleration sweep at 300 km/hr shows the distance falling steeply and then flattening, 353.9 m at 1g, 177.0 m at 2g, 118.0 m at 3g, 88.5 m at 4g, 70.8 m at 5g and 59.0 m at 6g.

The speed sweep at 5g shows the v² effect clearly: doubling the speed from 100 to 200 km/h roughly quadruples the distance, from 7.9 m to 31.5 m. At 350 km/h the distance is 96.4 m.

The two tables and the graph are in the results folder.

## Limitation
This calculator uses a simple constant-deceleration model. In real breaking, deceleration is not constant. The downforce changes, grip changes, tyre pressure, track condition, and the driver modulates the brake pedal as needed are some of the factors that affect the breaking distance. Also the real F1 cars can peak above 5g. The results achieved are hence a clean comparison of speed and deceleration, not a true measure of actual braking distance. 
