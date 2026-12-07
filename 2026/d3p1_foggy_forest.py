## count number of tree squares in map (4 corners)

h = 0 # input map height
w = 0 # input map width
formation_count = 0

input = open("03input").read().splitlines()
h = len(input)
w = len(input[0])


def count_tree_formations(y, x, size = 0):
    size += 1
    if y + size >= h or x + size >= w:
        return
    
    if input[y][x + size] == "#":
        if input[y + size][x] == "#":
            if input[y + size][x + size] == "#":
                global formation_count
                formation_count += 1
            
    count_tree_formations(y, x, size)


# check every node that could start 
# a tree square formation
for y in range (h - 1):
    for x in range (w - 1):
        if input[y][x] == "#":
            count_tree_formations(y, x)

    
print(formation_count)
