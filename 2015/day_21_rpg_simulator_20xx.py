# --- Day 21: RPG Simulator 20XX ---
# just wanted to eyeball the equipment and use my own brains for this one 
# so this isn't a programmatic way to solve this rp game.
# and what would be the the fun in that anyways? games are for fun.

# armor calculation
print("this amt of armor means player dies at end of turn")
for x in range(9):
    print(x, ": ", (100/max((8-x), 1)))

#damage calculation
print("this amt of dmg means boss dies at beginning of turn")
for x in range(3, 12, 1):
    print(x, ": ", int(109/(x - 2)) + 1 )

# minmaxing printmaxing
print("2 armor and 9 damage costs: ", 40 + 50   + 31)
print("2 armor and 9 damage costs: ", 40 + 50   + 31)
print("3 armor and 8 damage costs: ", 40 + 25   + 31 + 20)
print("3 armor and 8 damage costs: ", 40 + 25   + 31 + 20)
print("4 armor and 7 damage costs: ", 40        + 31 + 40 )
print("5 armor and 6 damage costs: ", 25        + 31 + 20 + 40)
print("6 armor and 5 damage costs: ", 10        + 53 + 40 + 20)
print("7 armor and 4 damage costs: ", 8         + 75 + 20 + 40 )

print("price per point of armor")
print(1, (13/1))
print(2, (31/2))
print(3, (51/3))
print(4, (71/4))
print(5, (91/5))
print(6, (113/6))

print("price per point of damage")
print(4, (8/4))
print(5, (10/5))
print(6, (25/6))
print(7, (40/7))
print(8, (65/8))
print(9, (90/9))
print(10, (115/9))


#p2 maxmining
# most amount of gold to lose the fight
print("spending most to lost(sic)")
print("0 armor and 10 damage costs: ", 100 + 50 + 10 + 0)
print("1 armor and 9 damage costs: ", 100 + 50 + 8 + 13)
print("2 armor and 8 damage costs: ", 100 + 25 + 8 + 31)
print("3 armor and 7 damage costs: ", 100 + 8 + 80) # best rings + crappy weapon
