# Aussie Meat Pies & Pizza Co.
# Internal Order System: Drone Dispatch

deliveries_waiting = 3

# Drones are launching in massive swarms
drones_per_delivery = 1
swarm_factor = 1
redundancy_drones = 0
escort_drones = 0

total_drones = (deliveries_waiting * swarm_factor) + redundancy_drones + escort_drones

print("DELIVERIES:", deliveries_waiting)
print("DRONES LAUNCHED:", total_drones)
