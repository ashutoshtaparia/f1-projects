# Speeds to test, in km/h
speeds_kmh = [100, 200, 300, 350]

# Decelerations to test, in g
decelerations_g = [1, 2, 3, 4, 5, 6]

# Convert km/h to m/s: divide by 3.6
speeds_ms = [speed / 3.6 for speed in speeds_kmh]

# Convert g to m/s2: multiply by 9.81
decelerations_ms2 = [g * 9.81 for g in decelerations_g]

# Headline case: 300 km/h at 5g
speed_ms = 300 / 3.6
decel_ms2 = 5 * 9.81
distance = speed_ms ** 2 / (2 * decel_ms2)
time = speed_ms / decel_ms2
print("Headline distance:", round(distance, 1), "m")
print("Headline time:", round(time, 2), "s")

# Deceleration sweep at 300 km/h
print("Deceleration sweep at 300 km/h:")
for g, a in zip(decelerations_g, decelerations_ms2):
    d = speed_ms ** 2 / (2 * a)
    print(g, "g:", round(d, 1), "m")

# Speed sweep at 5g
print("Speed sweep at 5g:")
for v_kmh, v_ms in zip(speeds_kmh, speeds_ms):
    d = v_ms ** 2 / (2 * decel_ms2)
    print(v_kmh, "km/h:", round(d, 1), "m")