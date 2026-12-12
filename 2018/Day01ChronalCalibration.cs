namespace _2018
{
    using Utils.IO;
    using Utils.Parser;

    public class Problem01
    {
        string _realData = @"E:\Git\aoc\advent-of-code-all-years\2023\VS\2018\Day01\Data.txt";

        /// <summary>
        /// Add and substract based on instruction.
        /// </summary>
        public void Part1()
        {
            var nums = Parser.GetNumbersInt(File.ReadAllText(_realData));
            IO.Print(nums.Aggregate((a, b) => a + b));
        }

        /// <summary>
        /// See which goal is travelled twice when looping the inputs.
        /// </summary>
        public void Part2()
        {
            var nums = Parser.GetNumbersInt(File.ReadAllText(_realData));

            var results = new List<int>();
            var goal = 0;
            for (int i = 0; i < 100000000; i++)
            {
                goal += nums[i % nums.Count];

                if (results.Contains(goal))
                {
                    IO.Print(goal);
                    break;
                }

                results.Add(goal);
            }
        }
    }
}
