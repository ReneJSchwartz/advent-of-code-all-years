print("Day 8 - Word Pass - Part 1")

local input = "abcd"
local str = input
local passwordStart = 15
local passwordLength = 5
local neededLength = passwordStart + passwordLength

str = str .. string.sub(str, 1, 1)
for i = 2, 500 do
	str = str .. string.reverse(string.sub(str, i, 2 * i - 1))
	if string.len(str) >= neededLength then
		print(i)
		print(string.len(str))
		print(string.sub(str, passwordStart, neededLength - 1))
		break
	end
end
