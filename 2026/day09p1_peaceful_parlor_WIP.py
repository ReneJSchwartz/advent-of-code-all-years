input = open("09input").read().splitlines()
h = len(input)
w = len(input[0])

# components
c = {} 

def place_inputs():
    for y in range (h):
        for x in range (w):
            c[f'{y},{x}'] = input[y][x]

# replace at position
def replace(y, index, char):
    input[y] = input[y][:index] + char + input[y][index + 1:]

#f_top_req = "#"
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
                if left in "#7J" and \
                   top  in "#LJ":
                    replace(y, x, "F")
                elif right in "#FL" and \
                     top in "#JL":
                    replace(y, x, "7")
                elif right in "#FL" and \
                     bottom in "#F7":
                    replace(y, x, "J")
                elif left in "#7J" and \
                     bottom in "#F7":
                    replace(y, x, "L")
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

place_inputs()
place_corners()
place_pipes()
place_corners()
place_pipes()

def print_board():
    for y in range (h):
        print(input[y])
print_board()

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
