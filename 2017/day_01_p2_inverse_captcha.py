## Given a looping sequence of numbers if the next number 
## is the same as current then add that number to total
## to create anti captcha number, in 1 millisecond.
## P2 asks to consider not the next element but the
## element halfway across forward.

input = open("d1input").read()

total = 0
index = 0
halfway = int(len(input) / 2)
for x in input:
    if x == input[(index + halfway) % len(input)]:
        total += int(x)
    index += 1
    
print(total)
