input = open("09input").read().splitlines()
h = len(input)
w = len(input[0])

c = {} # components

def place_inputs():
    for y in range (h):
        for x in range (w):
            c[f'{y},{x}'] = input[y][x]

def replace(y, index, char):
    input[y] = input[y][:index] + char + input[y][index + 1:]

def place_corners():
    for y in range (h):
        for x in range (w):
            if input[y][x] == ".":
                top = c.get(f'{y - 1},{x}', '#')
                left = c.get(f'{y},{x - 1}', '#')
                bottom = c.get(f'{y + 1},{x}', '#')
                right = c.get(f'{y},{x + 1}', '#')
                # place F, J, 7, L
                # F = left and top is not accessible
                if left in "#7J|" and \
                   top  in "#LJ-":
                    replace(y, x, "F")
                elif right in "#FL|" and \
                     top in "#JL-":
                    replace(y, x, "7")
                elif right in "#FL|" and \
                     bottom in "#F7-":
                    replace(y, x, "J")
                elif left in "#7J|" and \
                     bottom in "#F7-":
                    replace(y, x, "L")
                # corners as connectors
                elif left in "FL-" and \
                     bottom in "|JL":
                    replace(y, x, "7")
                elif right in "-J7" and \
                     top in "|F7":
                    replace(y, x, "L")
                elif right in "-J7" and \
                     bottom in "|LJ":
                    replace(y, x, "F")
                elif left in "-FL" and \
                     top in "|F7":
                    replace(y, x, "J")
                
    place_inputs()

def place_pipes():
    """straight pipes, that is"""
    for y in range (h):
        for x in range (w):
            if input[y][x] == ".":
                top = c.get(f'{y - 1},{x}', '#')
                left = c.get(f'{y},{x - 1}', '#')
                bottom = c.get(f'{y + 1},{x}', '#')
                right = c.get(f'{y},{x + 1}', '#')
        
                # -
                # connected statuses
                # nokia, connecting traces; nokia = connected
                nokia_left = left in "-FL"
                nokia_right = right in "-J7"
                top_obstructed = top in "#LJ-"
                bottom_obstructed = bottom in "#7F-"
                left_obstructed = left in "#|J7"
                right_obstructed = right in "#|FL"
                if top_obstructed and bottom_obstructed and \
                  (nokia_left or nokia_right):
                    replace(y, x, "-")
                    continue
                if nokia_left and nokia_right:
                    replace(y, x, "-")
                    continue
                if top_obstructed and bottom_obstructed and \
                   not right_obstructed and not left_obstructed:
                    replace(y, x, "-")
                    continue
                
                # |
                left_obstructed = left in "#|J7"
                right_obstructed = right in "#|FL"
                top_obstructed = top in "#-JL"
                bottom_obstructed = bottom in "#-F7"
                nokia_top = top in "|F7"
                nokia_bottom = bottom in "|JL"
                if left_obstructed and right_obstructed and \
                  (nokia_bottom or nokia_top):
                    replace(y, x, "|")
                    continue
                if nokia_top and nokia_bottom:
                    replace(y, x, "|")
                    continue
                if left_obstructed and right_obstructed and \
                   not bottom_obstructed and not top_obstructed:
                    replace(y, x, "|")
                    continue
                    
    place_inputs()



def print_board():
    for y in range (h):
        print(input[y])


def print_cost():
    cost = 0
    multipliers = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
        "#": 0,
        ".": 0
    }
    for y in range (h):
        for x in range (w):
            cost += multipliers[input[y][x]] * (1 + y + (x * 1000))
    print(f'cost {cost}')


if __name__ == "__main__":
    place_inputs()
    
    for x in range(200):
        if x % 2 == 0:
            place_corners()
        else:
            place_pipes()

    print_board()
    print_cost()
    
