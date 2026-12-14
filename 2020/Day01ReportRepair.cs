namespace _2020
{
    using Utils.IO;
    using Utils.Parser;

    public class Problem01
    {
        string _realData = @"E:\Git\aoc\advent-of-code-all-years\2023\VS\2020\Day01\Data.txt";

        /// <summary>
        /// See which items add up to 2020 and multiply them.
        /// </summary>
        public void Part1()
        {
            var nums = Parser.GetNumbersInt(File.ReadAllText(_realData));
            for (int i = 0; i < nums.Count; ++i)
            {
                var firstItem = nums[i];
                for (int j = 0; j < nums.Count; ++j)
                {
                    if (firstItem + nums[j] == 2020)
                    {
                        IO.Print(firstItem * nums[j]);
                        return;
                    }
                }
            }
        }
        
        /// <summary>
        /// See which items add up to 2020 and multiply them.
        /// </summary>
        public void Part2()
        {
            var nums = Parser.GetNumbersInt(File.ReadAllText(_realData));
            for (int i = 0; i < nums.Count; ++i)
            {
                for (int j = 0; j < nums.Count; ++j)
                {
                    for (int k = 0; k < nums.Count; ++k)
                    {
                        if (nums[i] + nums[j] + nums[k] == 2020)
                        {
                            IO.Print(nums[i] * nums[j] * nums[k]);
                            return;
                        }
                    }
                }
            }
        }
    }
}
