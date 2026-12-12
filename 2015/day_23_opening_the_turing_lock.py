"""Otherwise good but gives wrong answer."""
import re
import inspect

input = open("23_instructions").read().splitlines()

# 0,0 for p1, 1, 0 for p2 
registers = {'a': 1, 'b': 0}
starting_point = 0
done = False

count = 0

def process_instruction(index = 0):
    if (index < 0) or (index >= len(input)):
        global count
        print("DONE: ", registers, count)
        global done
        done = True
        return
    
    # avoids recursion limit of 1000
    count += 1
    if count > 800:
        global starting_point
        starting_point = index
        count = 0
        print(registers, index)
        return
    
    cmd = input[index]
    instruction = re.findall(r'\w+', cmd)
    #print(f'{index}: {instruction}, {registers}')

    if instruction[0] in ["jmp", "jio", "jie"]:
        skip = re.findall(r'\d+', cmd)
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
                return
        elif instruction[0] == "jie": # jump if even
            register = re.findall(r'[ab]', cmd)
            if registers[register[0]] % 2 == 0:
                process_instruction(index + amt)
                return
            else:
                process_instruction(index + 1)
                return
    elif instruction[0] in ["hlf", "tpl", "inc"]:
        register = re.findall(r'[ab]', cmd)
        if instruction[0] == "hlf": # half the register
            registers[register[0]] *= 0.5
            process_instruction(index + 1)
            return
        elif instruction[0] == "tpl": # triple the register
            registers[register[0]] *= 3
            process_instruction(index + 1)
            return
        elif instruction[0] == "inc": # increment the register by one
            registers[register[0]] += 1
            process_instruction(index + 1)
            return




def reset_registers_starting_point():
    global registers
    registers = {'a': 0, 'b': 0}
    global starting_point
    starting_point = 0

def test_jump_positive_ex_3():
    instructions = """inc a
jmp +3
inc a
inc a
inc a
inc a
"""
    global input
    input = instructions.splitlines()
    process_instruction(starting_point)
    print(inspect.currentframe().f_code.co_name, 
        registers["a"] == 3)
    reset_registers_starting_point()

def test_jump_negative_oob_lt10_ex_2():
    instructions = """inc a
jmp +3
inc a
jmp -10
inc a
jmp -2
inc a
"""
    global input
    input = instructions.splitlines()
    process_instruction(starting_point)
    print(inspect.currentframe().f_code.co_name, 
        registers["a"] == 2)
    reset_registers_starting_point()

def main():
    # TESTS, could separate to another class
    # working as intended
    #test_jump_positive_ex_3()
    # caught 1 bug, with regex digit not having +, fixed program
    #test_jump_negative_oob_ex_2()

    for x in range(10):
        if done:
            break
        process_instruction(starting_point)
    

if __name__ == "__main__":
    main()
    
