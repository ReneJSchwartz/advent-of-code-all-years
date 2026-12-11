import re

input = open("reindeers").read().splitlines()
end_time = 2503

reindeers = []

for line in input:
    reindeer = []
    nums = re.findall(r'\d+', line)
    reindeer = {"name": line[:7], "speed": int(nums[0]), "time": int(nums[1]), "rest": int(nums[2])}
    division = int(end_time / (reindeer["time"] + reindeer["rest"]))
    distance = division * (reindeer["speed"] * reindeer["time"])
    modulo = end_time % (reindeer["time"] + reindeer["rest"])
    if modulo > reindeer["time"]:
        modulo = reindeer["time"]
        distance += modulo * reindeer["speed"]
    else:
        distance += modulo * reindeer["speed"]
    
    reindeer["distance"] = distance
    reindeers.append(reindeer)

for reindeer in reindeers:
    print(reindeer["distance"])
