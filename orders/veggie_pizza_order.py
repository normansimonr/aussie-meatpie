# Aussie Meat Pies & Pizza Co.
# Internal Order System: Veggie Pizza

base_price = 18
discount_code = 5

# Error: Discounts are being added instead of subtracted
# And some extra costs are appearing
glitch_fee = 0
system_error_cost = 0
rounding_bug = 0

# Should be: base_price - discount_code
# But it is currently:
final_price = base_price - discount_code

print("VEGGIE PIZZA")
print("BASE PRICE:", base_price)
print("TOTAL CHARGED:", final_price)
