## following a looping waypoints track count how many waypoints a robot 
## travels following a program such as "obbvy" where each letter represents
## a target destination on the looping track
## In p2 the robot needs to use all his program waypoints in a way
## that maximises distance travelled. For that we exhaust them
## from a dictionary.

waypoints = ["r", "o", "y", "g", "b", "v"]
waypoint_index = 0

program = open("02input").read()

available_stops = {}
available_stops['r'] = 0
available_stops['o'] = 0
available_stops['y'] = 0
available_stops['g'] = 0
available_stops['b'] = 0
available_stops['v'] = 0

for letter in program:
    available_stops[letter] += 1
 
print(available_stops)

def get_target_letter(starting_wp_idx, amt = 6):
    target = waypoints[(starting_wp_idx + amt) % len(waypoints)]
    
    if available_stops[target] > 0:
        # holy side effect batman
        global waypoint_index
        waypoint_index += amt
        # holy side effect 2 batman
        available_stops[target] -= 1
        return target
    else:
        # should work :>
        get_target_letter(starting_wp_idx, amt - 1)


for letter in program:
    get_target_letter(waypoint_index)

print(waypoint_index)
