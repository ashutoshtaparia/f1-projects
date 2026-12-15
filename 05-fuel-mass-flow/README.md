# Project 5: Fuel Mass Flow and Powertrain Thermodynamics

## Objective

This project investigates how much theoretical useful power can be produced from a fuel mass flow limit of 100 kg/h. It also examines how thermal efficiency changes that power when the fuel flow remains fixed. The aim is to show why efficiency is so valuable when the chemical energy entering a power unit is limited.

## Method

I converted the fuel mass flow from kilograms per hour into kilograms per second and grams per second. I then multiplied the mass flow by the fuel lower heating value to calculate the theoretical thermal power supplied by the fuel. Useful power was calculated by multiplying thermal power by thermal efficiency. I compared useful power at 45% and 50% efficiency, swept efficiency from 40% to 55% in steps of one percentage point, and repeated the sweep at fuel flows of 90, 95 and 100 kg/h.

The main relationships used were:

```text
Thermal power = fuel mass flow x fuel lower heating value
Useful power = thermal power x thermal efficiency
```

## Assumptions

- The maximum fuel mass flow is 100 kg/h.
- The fuel is represented by typical racing gasoline with a lower heating value of 43.5 MJ/kg.
- The lower heating value comes from John Coxon's "Home Grown Power" article for Autoindustry and EEMS.
- The exact composition and lower heating value of a Formula 1 fuel blend are not assumed to be known.
- Fuel flow is steady and operating at the stated limit for the main calculation.
- Thermal efficiency represents the overall fraction of fuel chemical energy converted into useful power.
- The calculation is theoretical and does not model a specific power unit.

Source: http://eemsonline.co.uk/articles/23-08-06

## Results

At 100 kg/h, the fuel mass flow is 0.02778 kg/s, which is 27.78 g/s. Using a lower heating value of 43.5 MJ/kg gives a theoretical fuel thermal power of 1.208 MW, or 1208.3 kW.

| Thermal efficiency | Theoretical useful power |
|---:|---:|
| 45% | 543.8 kW / 729.2 hp |
| 50% | 604.2 kW / 810.2 hp |

Increasing efficiency from 45% to 50% adds 60.4 kW, or 81.0 hp, without increasing fuel flow. This is an 11.11% relative increase in useful power. The efficiency increase is five percentage points, while the relative power gain is larger because it is measured against the useful power produced at 45% efficiency.

![Figure 1: Theoretical useful power against thermal efficiency](results/figure-1-power-vs-efficiency.png)

Figure 1 shows a straight-line relationship between thermal efficiency and theoretical useful power. This happens because thermal power is fixed in the sweep, so each additional percentage point of efficiency converts the same additional amount of fuel energy into useful power.

![Figure 2: Useful power sensitivity to fuel flow](results/figure-2-sensitivity-90-95-100.png)

At the same thermal efficiency, theoretical useful power falls when fuel flow drops below 100 kg/h because less fuel supplied each second means less chemical energy entering the power unit. With the same fuel lower heating value, running at 95 kg/h produces 5% less useful power than running at 100 kg/h at the same efficiency. Running at 90 kg/h produces 10% less useful power than running at 100 kg/h at the same efficiency.

## Losses

The fuel energy that does not become useful power is lost through several paths. Hot exhaust gas carries energy away from the engine, while the cooling system rejects heat through the coolant and radiators. Friction in moving components converts some mechanical energy into heat. Energy recovery is also incomplete because exhaust energy, braking energy and electrical energy cannot all be captured and reused without conversion losses. This project represents those combined effects through overall thermal efficiency rather than assigning separate percentages to each loss path.

## Conclusion

Small efficiency gains matter in Formula 1 because fuel flow places a ceiling on the chemical energy entering the power unit each second. Once that ceiling is reached, the team cannot simply burn more fuel to recover power lost as heat. A higher efficiency means a larger share of the same fuel energy becomes useful work. In this model, moving from 45% to 50% efficiency adds 60.4 kW without increasing fuel flow. That extra power could help acceleration and top speed, although the lap-time benefit would depend on the circuit, gearing, traction, hybrid deployment and aerodynamic drag. Efficiency also gives engineers more freedom. They can use the gain for performance, reduce fuel load for the same power, or manage temperatures and deployment with a larger margin. The gain looks small as a percentage, but at this scale it represents a substantial amount of power.

## Limitations

This is a simplified theoretical model rather than a simulation of a complete Formula 1 power unit. It uses a representative racing-gasoline lower heating value because the exact properties of a Formula 1 fuel blend are not public. It assumes steady fuel flow and applies one overall thermal efficiency to the complete energy conversion process. It does not separately model engine speed, engine load, turbocharging, hybrid energy recovery, battery deployment, drivetrain losses, cooling requirements, ambient conditions or transient operation. The efficiency sweep is intended to show the mathematical relationship clearly, and it does not claim that every efficiency in the sweep is achievable in practice.

## Files

- `calc.py` contains the complete calculation and its checks.
- `results/table-efficiency-sweep.csv` contains the efficiency sweep data.
- `results/figure-1-power-vs-efficiency.png` shows useful power against thermal efficiency at 100 kg/h.
- `results/figure-2-sensitivity-90-95-100.png` compares useful power at fuel flows of 90, 95 and 100 kg/h.

## Running the project

The script requires Python with pandas and Matplotlib. Run it from the project folder with:

```powershell
py calc.py
```
