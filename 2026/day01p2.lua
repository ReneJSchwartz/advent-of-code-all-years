-- Multiply 3 least common box types together.

-- note: sharing inputs is not permitted
local input = [[42
67
90
67
0
0]]

local lowestNums = {}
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
	
	local prevLowestNum = 0
	local lowestNum

	for topPick = 1, 3 do
		lowestNum = 9999

		for _, v in pairs(assosiativeArrayRanking) do
			if v < lowestNum and v > prevLowestNum then
					lowestNum = v
			end
		end

		prevLowestNum = lowestNum
		table.insert(lowestNums, lowestNum)
	end
	
	
	for k, v in pairs(assosiativeArrayRanking) do
		if v <= lowestNums[2] then
			table.insert(mostCommonTypes, k)
		end	
	end

	multipliedTogether = mostCommonTypes[1] * mostCommonTypes[2] * mostCommonTypes[3]
end

function love.draw()
	love.graphics.print("assosiativeArrayRanking: " .. dump(assosiativeArrayRanking), 50, 50)
	love.graphics.print("lowestNums: " .. dump(lowestNums), 50, 100)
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
