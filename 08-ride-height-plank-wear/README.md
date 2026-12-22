# Project 8: Ride Height vs. Plank Wear

## Objective

The objective of this project is to study the trade-off between running a Formula 1 car low for aerodynamic performance and keeping the underfloor plank legal. As speed rises, downforce compresses the suspension and reduces plank clearance. If the plank touches the track too much, it wears. The wear limit used in this study is 1.0 mm, and exceeding the allowed wear can lead to disqualification.

## Method

The same 798 kg baseline car from the earlier projects is used. Downforce is calculated from 50 km/h to 350 km/h using dynamic pressure, a reference area of 1.50 m² and a constant downforce coefficient of 4.00. The downforce is split 45% to the front axle and 55% to the rear axle, then divided equally between the two corners of each axle.

Three effective corner stiffness cases are studied: soft at 150 N/mm, medium at 250 N/mm and stiff at 350 N/mm. The baseline static ride height is 40.0 mm. Deflection is calculated by dividing corner load by stiffness, and running clearance is calculated by subtracting deflection from static ride height. The rear corner carries more aerodynamic load, so it is the limiting corner in this model.

A trade-off study then compares static ride heights from 30.0 mm to 50.0 mm for all three stiffness cases. The selected setup is the lowest static ride height that still keeps at least 5.0 mm of modelled clearance at 350 km/h. This margin allows some room for effects that are not included in the model, such as bumps and tyre compression.

![Downforce vs. Speed](results/figure-1-downforce-vs-speed.png)

## Result

At 300 km/h, the model gives 25.52 kN of downforce, which is 3.260 times the weight of the 798 kg car. The aerodynamic load is 5,742.2 N per front corner and 7,018.2 N per rear corner. Rear deflection at 300 km/h is 46.8 mm for the soft case, 28.1 mm for the medium case and 20.1 mm for the stiff case.

From the 40.0 mm baseline ride height, the soft setup reaches plank contact at 277.4 km/h and has -6.8 mm clearance at 300 km/h. The medium setup has 11.9 mm clearance at 300 km/h and only 1.8 mm clearance at 350 km/h, with calculated contact at 358.1 km/h. The stiff setup has 19.9 mm clearance at 300 km/h and 12.7 mm clearance at 350 km/h, with calculated contact at 423.7 km/h. The medium and stiff contact speeds are outside the studied speed sweep, so they are model extrapolations.

The recommended setup from the trade-off study is the stiff case at 350 N/mm with a 35.0 mm static ride height. It gives 14.9 mm clearance at 300 km/h, 7.7 mm clearance at 350 km/h and a calculated contact speed of 396.3 km/h. It is the lowest ride height in the study that keeps the required 5.0 mm margin at 350 km/h. The medium setup can also meet the margin, but it needs a 45.0 mm static ride height, so the car sits 10.0 mm higher. The soft setup does not meet the margin at any ride height tested. The trade-off is that the stiff setup should be less compliant over bumps and kerbs, so the recommendation is based on plank clearance and ride height, not on complete car performance.

![Running Clearance vs. Speed](results/figure-2-clearance-vs-speed.png)

## Limitation

This model predicts plank-contact risk, not plank wear in millimetres. Negative clearance means the simplified model has run out of clearance. It does not mean the plank physically passes through the track or wears by that amount.

The downforce coefficient is held constant, but in reality it changes with ride height, steering, yaw and car attitude. The model is heave-only, so it does not include rake or pitch. It assumes straight-line running with equal left and right corner loads. Tyre deflection, bumps, kerbs, damper transients, DRS or active-aero changes, floor stall and progressive heave-spring behaviour are not included.

The results achieved are hence a modelled plank-contact speed of 277.4 km/h for the soft setup and a recommended stiff setup of 350 N/mm at 35.0 mm static ride height, with 7.7 mm clearance at 350 km/h and calculated contact at 396.3 km/h.
