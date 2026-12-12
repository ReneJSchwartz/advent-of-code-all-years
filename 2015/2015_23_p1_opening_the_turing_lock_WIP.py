"""Otherwise good but gives wrong answer."""

import re

input = open("23_instructions").read().splitlines()

registers = {'a': 0.0, 'b': 198}
starting_point = 0
done = False

count = 0
def process_instruction(index = 0):
    if index < 0 or index >= len(input):
        global count
        print("DONE: ", registers, count)
        global done
        done = True
        return
    
    # avoids recursion limit of 1000
    count
    count += 1
    if count > 990:
        global starting_point
        starting_point = index
        count = 0
        print(registers, index)
        return
    
    cmd = input[index]
    instruction = re.findall(r'\w+', cmd)

    if instruction[0] in ["jmp", "jio", "jie"]:
        skip = re.findall(r'\d', cmd)
        pos = re.findall(r'[+]', cmd)
        amt = int(skip[0]) if pos else (-1 * int(skip[0]))
        if instruction[0] == "jmp": # jump
            process_instruction(index + amt)
            return
        elif instruction[0] == "jio": # jump if one
            register = re.findall(r'[ab]', cmd)
            if registers[register[0]] == 1:
                process_instruction(index + amt)
                return
            else:
                process_instruction(index + 1)
        elif instruction[0] == "jie": # jump if even
            register = re.findall(r'[ab]', cmd)
            if registers[register[0]] % 2 == 0:
                process_instruction(index + amt)
                return
            else:
                process_instruction(index + 1)
    elif instruction[0] in ["hlf", "tpl", "inc"]:
        register = re.findall(r'[ab]', cmd)
        if instruction[0] == "hlf": # half the register
            registers[register[0]] *= 0.5
        elif instruction[0] == "tpl": # triple the register
            registers[register[0]] *= 3
        elif instruction[0] == "inc": # increment the register by one
            registers[register[0]] += 1

        process_instruction(index + 1)
        
    
def main():
    for x in range(10):
        if done:
            break
        process_instruction(starting_point)
    

if __name__ == "__main__":
    main()
