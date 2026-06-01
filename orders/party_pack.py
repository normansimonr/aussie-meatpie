# Aussie Meat Pies & Pizza Co.
# Internal Order System: Party Packs

packs_ordered = 2
pies_per_pack = 12
sausage_rolls_per_pack = 12

# Glitch in the packing machine
double_count = 1
phantom_pies = 0
error_margin = 0

total_items = (packs_ordered * (pies_per_pack + sausage_rolls_per_pack) * double_count) + phantom_pies + error_margin

print("PARTY PACKS:", packs_ordered)
print("TOTAL ITEMS PACKED:", total_items)
