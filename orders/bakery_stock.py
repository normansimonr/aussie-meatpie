# Aussie Meat Pies & Pizza Co.
# Internal Stock System: Bakery Stock

pies_baked_today = 200
pies_sold_today = 150

# The stock counter is showing impossible numbers
ghost_stock = 500
return_glitch = 250
broken_sensor_offset = 100

current_stock = (pies_baked_today - pies_sold_today) + ghost_stock + return_glitch + broken_sensor_offset

print("PIES BAKED:", pies_baked_today)
print("PIES SOLD:", pies_sold_today)
print("REPORTED STOCK ON HAND:", current_stock)
