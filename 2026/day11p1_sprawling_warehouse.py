# plus added first line e.g. acc = 2026
input = open("11input").read().splitlines()

for cmd in input:
    if "if" in cmd:
        cmd += " else acc"
    exec(cmd)
print(acc)
