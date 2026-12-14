using Utils.Rgx;
using Utils.Parser;
using Utils.IO;
using System.Text.RegularExpressions;

namespace _2020
{
    public class Problem02
    {
        string _realData = @"E:\Git\aoc\advent-of-code-all-years\2023\VS\2020\Day02\Data.txt";
        
        /// <summary>
        /// Count how many passwords have the char between min and max times.
        /// </summary>
        public void Part1()
        {
            var lines = File.ReadAllLines(this._realData);
            var accepted = 0;
            foreach (var line in lines)
            {
                var minMax = Parser.GetNumbersIntPositive(line).ToArray();
                var letter = char.Parse(Rgx.FirstLetter(line));
                var chars = 
                    from c in line
                    where c == letter
                    select c;
                if (chars.Count() > minMax[0] && chars.Count() <= minMax[1] + 1)
                {
                    accepted++;
                }
            }
            IO.Print(accepted);
        }

        /// <summary>
        /// Count how many passwords have the character at exactly
        /// one index (one indexed instead of zero indexed).
        /// </summary>
        public void Part2()
        {
            var lines = File.ReadAllLines(this._realData);
            var accepted = 0;
            foreach (var line in lines)
            {
                var indexes = Parser.GetNumbersIntPositive(line).ToArray();
                var letter = char.Parse(Rgx.FirstLetter(line));
                var hits = 0;
                var password = line.Split(": ")[1];
                hits += password[indexes[0] - 1] == letter ? 1 : 0;
                hits += password[indexes[1] - 1] == letter ? 1 : 0;
                if (hits == 1)
                {
                    accepted++;
                }
            }
            IO.Print(accepted);
        }
    }
}
