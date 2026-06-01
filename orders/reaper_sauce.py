# Aussie Meat Pies & Pizza Co.
# Internal Order System: Reaper Sauce Levels

requested_drops = 2

# Warning: Sauce levels are dangerously high
safety_override = 50
pressure_glitch = 30
valve_malfunction = 20

actual_drops = requested_drops + safety_override + pressure_glitch + valve_malfunction

print("REAPER SAUCE ORDER")
print("REQUESTED DROPS:", requested_drops)
print("ACTUAL DROPS ADDED:", actual_drops)
print("CAUTION: EXTREME HEAT")
