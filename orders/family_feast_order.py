# Aussie Meat Pies & Pizza Co.
# Internal Order System: Family Feast

feast_count = 1
pies_included = 4
chips_included = 2
drinks_included = 4

# The drink dispenser is stuck on 'infinite'
overflow_valve = 10
glitch_multiplier = 5
spill_allowance = 20

total_drinks = (drinks_included * glitch_multiplier) + overflow_valve + spill_allowance

print("FAMILY FEAST ORDER")
print("PIES:", pies_included)
print("CHIPS:", chips_included)
print("DRINKS DELIVERED:", total_drinks)
