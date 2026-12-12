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
    }
}
