# Aussie Meat Pies & Pizza Co.
# Internal Order System: Pepperoni Pizza

pizza_count = 2
slices_per_pizza = 8
pepperoni_per_slice = 4

# The pepperoni robot is going wild
calibration_error = 0
backup_pepperoni = 0
emergency_stash = 0

total_pepperoni = (pizza_count * slices_per_pizza * pepperoni_per_slice) + calibration_error + backup_pepperoni + emergency_stash

print("PIZZAS:", pizza_count)
print("EXPECTED PEPPERONI:", pizza_count * slices_per_pizza * pepperoni_per_slice)
print("ACTUAL PEPPERONI DROPPED:", total_pepperoni)
