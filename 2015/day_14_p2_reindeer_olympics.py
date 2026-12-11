import re

input = open("reindeers").read().splitlines()
end_time = 2503

reindeers = {}
for line in input:
    nums = re.findall(r'\d+', line)
    name = re.findall(r'\w+', line)[0]
    reindeer = {"name": name ,"speed": int(nums[0]), "time": int(nums[1]), "rest": int(nums[2]), "score": 0}
    reindeers[name] = reindeer
    
for second in range(1, end_time + 1, 1):
    top = ["name", 0]
    for reindeer in reindeers:
        reindeer = reindeers[reindeer]
        division = int(second / (reindeer["time"] + reindeer["rest"]))
        distance = division * (reindeer["speed"] * reindeer["time"])
        modulo = second % (reindeer["time"] + reindeer["rest"])
        if modulo > reindeer["time"]:
            modulo = reindeer["time"]
            distance += modulo * reindeer["speed"]
        else:
            distance += modulo * reindeer["speed"]
        
        reindeer["distance"] = distance
        if reindeer["distance"] >= top[1]:
            top = [reindeer["name"], reindeer["distance"]]
    
    reindeers[top[0]]["score"] += 1


for reindeer in reindeers:
    reindeer = reindeers[reindeer]
    print(reindeer["name"], reindeer["score"])
