## given a looping sequence of numbers if the next number 
## is the same as current then add that number to total
## to create anti captcha number, in 1 millisecond

input = open("d1input").read()

total = 0
index = 0
for x in input:
    if x == input[(index + 1) % len(input)]:
        total += int(x)
    index += 1
    
print(total)
