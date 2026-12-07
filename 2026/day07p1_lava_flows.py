import re

input = open("07input").read().splitlines()

ats = {}
betweens = {}
froms = {}

def print_dicts():
    print("ats: ", ats)
    print("betweens: ", betweens)
    print("froms: ", froms)

# initial sorting
for clue in input:
    item = clue.partition(' ')[0]
    if item == "SHOVEL":
        betweens[item] = re.findall(r'[A-Z]+\b', clue)[1:]
    if "at" in clue:
        ats[item] = re.findall(r'\d+', clue)
    if "between" in clue:
        betweens[item] = re.findall(r'[A-Z]+\b', clue)[1:]
    if "from" in clue:
        froms[item] = re.findall(r'[+-]\d+', clue)
        froms[item] = [froms[item][0], froms[item][1], clue.split()[-1]] 
        

def process_froms():
    for unknown in froms:
        if froms[unknown] == None:
            continue
        
        target = froms[unknown][2]
        if target in ats:
            x_delta = int(froms[unknown][0]) 
            y_delta = int(froms[unknown][1])
            ats[unknown] = [int(ats[target][0]) + x_delta, int(ats[target][1]) + y_delta]
            froms[unknown] = None


def process_betweens():
    for unknown in betweens:
        if betweens[unknown] == None:
            continue
        
        a = betweens[unknown][0]
        b = betweens[unknown][1]
        if a in ats and b in ats:
            x = int(( int(ats[a][0]) + int(ats[b][0]) ) * 0.5)
            y = int(( int(ats[a][1]) + int(ats[b][1]) ) * 0.5)
            ats[unknown] = [x, y]
            betweens[unknown] = None


for x in range(100):
    if x % 2 == 0:
        process_froms()
    else:
        process_betweens()


print(ats['SHOVEL'])
