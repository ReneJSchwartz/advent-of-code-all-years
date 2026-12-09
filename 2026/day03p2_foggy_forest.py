## Count number of tree squares in map (4 corners).
## In this p2 the squares can be rotated, which here
## means that they can rotate on the perimeter.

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

    # spin the square around
    for delta in range(size):
        #print(f"{x},{y}, delta {delta}, size {size}")
        # NW goes RIGHT
        if input[y][x + delta] == "#":
            #print(f"{x},{y} NW w/ delta {delta} 1/4 size {size}")
            # NE goes DOWN + positive X offset
            if input[y + delta][x + size] == "#":
                #print(f"{x},{y} NE found 2/4")
                # SE goes LEFT + X and Y offset
                if input[y + size][x + size -delta] == "#":
                    #print(f"{x},{y} SE 3/4")
                    # SW goes UP + Y offset
                    if input[y + size - delta][x] == "#":
                        #print(f"{x},{y} SW (4/4 corners found)")
                        global formation_count
                        formation_count += 1
            
    count_tree_formations(y, x, size)


# check every node that could start 
# a tree square formation
for y in range (h - 1):
    for x in range (w - 1):
        count_tree_formations(y, x)

    
print(formation_count)
