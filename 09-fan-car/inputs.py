# Project 9 inputs: Downforce on Demand, McMurtry Speirling fan car
# Modelled car: Goodwood prototype (not the production Speirling PURE)
#
# Manufacturer-quoted anchors, McMurtry Goodwood specification:
# under 1,000 kg, 1,000 bhp/tonne, over 2,000 kg downforce at all speeds.
# Source: mcmurtry.com, Goodwood Festival of Speed specification.
# McMurtry also states over 80 hp of fan power, condition unspecified.
# Production PURE is a different variant: about 1,350 kg, quoted 3g cornering.
# Source: mcmurtry.com, Speirling PURE production specification.

prototype_mass_model_kg = 1000.0      # rounded upper-bound assumption
power_to_weight_bhp_per_tonne = 1000.0
fan_downforce_model_kg = 2000.0        # conservative round value
fan_power_quoted_hp_lower_bound = 80.0

pure_mass_kg = 1350.0                  # different variant, for the variant check only
pure_cornering_g = 3.0                 # PURE quoted cornering, not the prototype's

f1_mass_kg = 798.0
wing_downforce_at_250_kg = 2000.0      # assumed like-for-like at 250 km/h
mu_f1_slick = 1.5                      # assumed
sealed_area_m2 = 2.0                   # assumed
fan_efficiency = 0.70                  # assumed
wing_lift_to_drag = 5.0                # assumed
leakage_flows_m3_s = [0.5, 1.0, 2.0, 4.26]
gravity = 9.81
bhp_to_kw = 0.7457

fan_downforce_n = fan_downforce_model_kg * gravity
nominal_power_kw = power_to_weight_bhp_per_tonne * bhp_to_kw
pure_implied_mu = pure_mass_kg * pure_cornering_g / (pure_mass_kg + fan_downforce_model_kg)
prototype_3g_hypothetical_mu = prototype_mass_model_kg * 3.0 / (prototype_mass_model_kg + fan_downforce_model_kg)
suction_pressure_pa = fan_downforce_n / sealed_area_m2
fan_powers_kw = [suction_pressure_pa * flow / fan_efficiency / 1000 for flow in leakage_flows_m3_s]
implied_flow_for_80hp = fan_power_quoted_hp_lower_bound * bhp_to_kw * 1000 * fan_efficiency / suction_pressure_pa
wing_drag_n = fan_downforce_n / wing_lift_to_drag
wing_power_250_kw = wing_drag_n * (250 / 3.6) / 1000
wing_downforce_100_kg = wing_downforce_at_250_kg * (100 / 250) ** 2
wing_downforce_50_kg = wing_downforce_at_250_kg * (50 / 250) ** 2
f1_theoretical_g_full_downforce = mu_f1_slick * (f1_mass_kg + fan_downforce_model_kg) / f1_mass_kg
f1_theoretical_g_wing_50 = mu_f1_slick * (f1_mass_kg + wing_downforce_50_kg) / f1_mass_kg

print("Project 9 inputs")
print("Modelled car: Goodwood prototype")
print(f"Prototype mass model: {prototype_mass_model_kg:.1f} kg (quoted under 1000 kg)")
print(f"Power-to-weight quoted: {power_to_weight_bhp_per_tonne:.0f} bhp/tonne")
print(f"Nominal power at modelling mass: {nominal_power_kw:.1f} kW")
print(f"Fan downforce model: {fan_downforce_model_kg:.0f} kg ({fan_downforce_n:.0f} N, quoted over 2000 kg)")
print(f"PURE implied mu at quoted 3g: {pure_implied_mu:.2f}")
print(f"Prototype 3g hypothetical implied mu: {prototype_3g_hypothetical_mu:.2f}")
print(f"Suction pressure: {suction_pressure_pa:.0f} Pa")
for flow, power in zip(leakage_flows_m3_s, fan_powers_kw):
    print(f"Fan power at {flow:.2f} m3/s: {power:.1f} kW")
print(f"Implied flow for 80 hp: {implied_flow_for_80hp:.2f} m3/s")
print(f"Wing power at 250 km/h: {wing_power_250_kw:.1f} kW")
print(f"Wing-to-fan power ratio at anchored fan power: {wing_power_250_kw / fan_powers_kw[-1]:.1f}")
print(f"Wing downforce at 100 km/h: {wing_downforce_100_kg:.0f} kg")
print(f"Wing downforce at 50 km/h: {wing_downforce_50_kg:.0f} kg")
print(f"F1 theoretical cornering, full downforce: {f1_theoretical_g_full_downforce:.2f} g")
print(f"F1 theoretical cornering, wing at 50 km/h: {f1_theoretical_g_wing_50:.2f} g")