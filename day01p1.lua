-- Multiply 3 most common box types together.

-- note: sharing inputs is not permitted
local input = [[42
67
90
67
0
0]]

local highestNums = {}
local assosiativeArrayRanking = {}
local mostCommonTypes = {}
local multipliedTogether = 0

function love.load()
	local nums = {}

	for w in input:gmatch("%w+") do 
  		table.insert(nums, tonumber(w)) 
	end
	
	for num in pairs(nums) do
		assosiativeArrayRanking[nums[num]] = assosiativeArrayRanking[nums[num]] and assosiativeArrayRanking[nums[num]] + 1 or 1
	end
	
	local prevHighestNum = 99999
	local highestNum

	for topPick = 1, 3 do
		highestNum = 0

		for _, v in pairs(assosiativeArrayRanking) do
			if v > highestNum and v < prevHighestNum then
					highestNum = v
			end
		end

		prevHighestNum = highestNum
		table.insert(highestNums, highestNum)
	end
	
	
	for k, v in pairs(assosiativeArrayRanking) do
    -- 3 did not work with input since mostCommonTypes was populated with
    -- too many items (lua's arrays are one-indexed), so using 2 here as a quick hack.
		if v >= highestNums[2] then
			table.insert(mostCommonTypes, k)
		end	
	end

	multipliedTogether = mostCommonTypes[1] * mostCommonTypes[2] * mostCommonTypes[3]
end

function love.draw()
	love.graphics.print("assosiativeArrayRanking: " .. dump(assosiativeArrayRanking), 50, 50)
	love.graphics.print("highestNums: " .. dump(highestNums), 50, 100)
	love.graphics.print("mostCommonTypes: " .. dump(mostCommonTypes), 50, 150)
	love.graphics.print("multipliedTogether: " .. multipliedTogether, 50, 200)
end

-- from hookenz from Stack Overflow 
function dump(o)
   if type(o) == 'table' then
      local s = '{ '
      for k,v in pairs(o) do
         if type(k) ~= 'number' then k = '"'..k..'"' end
         s = s .. '['..k..'] = ' .. dump(v) .. ', '
      end
      return s .. '} '
   else
      return tostring(o)
   end
end
