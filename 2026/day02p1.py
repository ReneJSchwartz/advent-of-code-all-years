## following a looping waypoints track count how many waypoints a robot 
## travels following a program such as "obbvy" where each letter represents
## a target destination on the looping track

waypoints = ["r", "o", "y", "g", "b", "v"]
waypoint_index = 0

# in separate file because it is not ok to share inputs 
program = open("02input").read()

for letter in program:
    waypoint_index = waypoint_index + 1
    while waypoints[waypoint_index % len(waypoints)] != letter:
        waypoint_index = waypoint_index + 1
    
print(waypoint_index)
