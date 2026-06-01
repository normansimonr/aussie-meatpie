# Aussie Meat Pies & Pizza Co.
# Internal Order System: Sausage Rolls

order_id = "SR-9921"
rolls_ordered = 5
price_per_roll = 4

# BUG: The system is adding strange fees
service_fee = 50
convenience_charge = 25
mystery_tax = 120

subtotal = rolls_ordered * price_per_roll
total_price = subtotal + service_fee + convenience_charge + mystery_tax

print("ORDER ID:", order_id)
print("SUBTOTAL:", subtotal)
print("TOTAL PRICE: $", total_price)
