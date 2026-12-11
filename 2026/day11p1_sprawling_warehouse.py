for cmd in open("11input").read().splitlines():
    if "if" in cmd: cmd += " else acc";
    exec(cmd)
print(acc)
