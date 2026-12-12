# Project 3 — Build a Delta-Time Indicator

## Objective
To build a small timing screen in Python, like the ones shown on television during a race. It compares every lap against one reference lap, sector by sector, and shows whether each sector was faster or slower. The times taken are Max Verstappen's laps 4 to 13 from the 2026 Abu Dhabi Grand Prix race at Yas Marina, on 6 December 2026, which is his first stint of the race.

## Method
The sector times were typed into a CSV file (laps.csv) with four columns: lap, sector1, sector2 and sector3. The file was loaded in Python (delta_time.py) using Pandas, and the total lap time was calculated by adding the three sector times together.

The fastest lap in the data is chosen as the reference lap automatically. A variable at the top of the script can be changed to choose any other lap as the reference instead.

The delta for each lap and sector is calculated as the sector time minus the reference sector time, so a negative delta means faster and a positive delta means slower. The cumulative delta is also tracked across sectors 1 to 3, which shows the gap building up during the lap.

The fastest sector in each column is highlighted purple, exactly as on a real timing screen. The colours are chosen by the code using conditional logic: purple for the fastest sector, green for faster than the reference, white for equal to the reference and red for slower. The theoretical best lap is calculated by adding the three purple sectors together.

## Result
The reference lap is lap 4, with sector times of 18.426, 37.463 and 33.407 seconds, giving a lap time of 89.296 seconds.

The purple sectors are 18.403 seconds in sector 1 on lap 5, 37.463 seconds in sector 2 on lap 4 and 33.407 seconds in sector 3 on lap 4. The theoretical best lap is hence 89.273 seconds, only 0.023 seconds faster than the actual best lap, because lap 4 already contained the fastest sector 2 and sector 3 of the stint. The only time left was in sector 1.

After lap 4 the laps get steadily slower as the tyres wear. The lap delta grows from +0.052 seconds on lap 5 to +0.216 on lap 6, +0.357 on lap 8, +0.633 on lap 9 and +0.803 on lap 13. Most of the loss is in sector 3, where the delta grows from +0.062 seconds on lap 5 to +0.494 seconds on lap 13. Lap 5 and lap 7 were both faster than the reference lap in sector 1, by 0.023 and 0.013 seconds, but lost the time back later in the lap.

The coloured table, the delta table and the graph are in the results folder.

## Limitation
This comparison depends on the choice of reference lap, so a different reference lap would change every delta in the table. Race laps are also affected by traffic, fuel load and tyre wear, so a slower lap is not always a worse lap by the driver. Only ten laps from one stint are used, and the sector times were typed in from published timing data, so a typing error would go straight into the results. The results achieved are hence a clear picture of how the stint slowed down, not a true measure of the car's pace on every lap.
