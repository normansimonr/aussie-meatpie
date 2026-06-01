# Aussie Meat Pies & Pizza Co.
# Internal Order System: Veggie Pizza

base_price = 18
discount_code = 5

# Error: Discounts are being added instead of subtracted
# And some extra costs are appearing
glitch_fee = 10
system_error_cost = 15
rounding_bug = 20

# Should be: base_price - discount_code
# But it is currently:
final_price = base_price + discount_code + glitch_fee + system_error_cost + rounding_bug

print("VEGGIE PIZZA")
print("BASE PRICE:", base_price)
print("TOTAL CHARGED:", final_price)
