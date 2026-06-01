# Aussie Meat Pies & Pizza Co.
# Internal Order System: Meat Pies

customer_name = "Big Gazza"
pies_requested = 3

# SYSTEM ERROR: Variables below are causing over-delivery
multiplier_glitch = 1
extra_shipping_pies = 0
holiday_bonus = 0

# Calculation
total_to_ship = (pies_requested * multiplier_glitch) + extra_shipping_pies + holiday_bonus

print("CUSTOMER:", customer_name)
print("REQUESTED:", pies_requested)
print("------------------------")
print("SHIPPING TOTAL:", total_to_ship)
print("------------------------")
