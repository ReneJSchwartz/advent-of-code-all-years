input = open("09input").read().splitlines()
h = len(input)
w = len(input[0])

c = {} # components

def place_inputs():
    for y in range (h):
        for x in range (w):
            c[f'{y},{x}'] = input[y][x]

def replace(y, index, char):
    input[y] = input[y][:index] + str(char) + input[y][index + 1:]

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
                elif left in "F-" and \
                     bottom in "|JL":
                    replace(y, x, 7)
                elif right in "-J7" and \
                     top in "|F7":
                    replace(y, x, "L")
                elif right in "-J7" and \
                     bottom in "|LJ":
                    replace(y, x, "F")
                elif left in "-FL" and \
                     top in "|F7":
                    replace(y, x, "J")
                # TODO
                # plus adding random - and | pipes 
                # according to logic I don't understand
                # i.e. top F and right | resulting in |
                # where bottom is just . so | doesn't
                # connect to anything.
                # TODO 
                # add random corners to end of pipes
                # i.e. bottom oob and top | resulting in 
                # J or L?
                # NOTE
                # The problem with these 2 additional rules 
                # is they don't make any kind of logical sense
                # and aren't explained on the task page.
                # the logic would just have to be deduced
                # but I doubt I can do that since somebody else
                # came up with these seemingly arbitrary rules.
                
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
                if left in "-LF" and right in "-J7":
                    replace(y, x, "-")
                if top in "|F7" and bottom in "|LJ":
                    replace(y, x, "|")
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
        break # !!!!
        for x in range (w):
            cost += multipliers[input[y][x]] * (1 + y + (x * 1000))
    print(f'cost {cost}')


if __name__ == "__main__":
    place_inputs()
    
    for x in range(20):
        if x % 2 == 0:
            place_corners()
        else:
            place_pipes()

    print_board()
    print_cost()
