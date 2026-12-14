using Utils.Rgx;
using Utils.Parser;
using Utils.IO;

namespace _2020
{
    public class Problem02
    {
        string _realData = @"E:\Git\aoc\advent-of-code-all-years\2023\VS\2020\Day02\Data.txt";
        
        /// <summary>
        /// See which password have char between min and max times.
        /// </summary>
        public void Part1()
        {
            var lines = File.ReadAllLines(this._realData);
            var accepted = 0;
            foreach (var line in lines)
            {
                var minMax = Parser.GetNumbersIntPositive(line).ToArray();
                var letter = char.Parse(Rgx.FirstLetter(line));
                //IO.Print(letter);
                var chars = 
                    from c in line
                    where c == letter
                    select c;
                if (chars.Count() > minMax[0] && chars.Count() <= minMax[1] + 1)
                {
                    //IO.Print(line);
                    accepted++;
                }
            }
            IO.Print(accepted);
        }

        public void Part2()
        {

        }
    }
}
