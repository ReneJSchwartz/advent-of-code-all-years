using Utils.IO;
using Utils.Extensions.Day02P1Tuple;
using System.Text.RegularExpressions;

public class Problem02
{
    string _testDataP1 = @"E:\Git\aoc\advent-of-code-all-years\2023\VS\Day02\ExampleData.txt";
    string _testDataP2 = @"C:\Git\AdventOfCode2023\Day02\Part2ExampleData.txt";
    string _realData = @"E:\Git\aoc\advent-of-code-all-years\2023\VS\Day02\Data.txt";

    /// <summary>
    /// See if there's enough balls in a sack to grab.
    /// </summary>
    public void Part1()
    {
        var possibleGames = 0;
        var sack = new Dictionary<string, int>();
        var possibleGameIds = new List<int>();

        foreach (var line in IO.Lines(_realData))
        {
            var games = line.Split(":")[1].Split(";");
            var possible = true;
            foreach (var game in games)
            {
                PutBallsInSack();
                if (possible == false)
                {
                    break;
                }
                var instructions = game.Split(",");
                foreach (var instruction in instructions)
                {
                    (int number, string color) = instruction.Trim();
                    sack[color] -= number;
                    if (sack[color] < 0)
                    {
                        possible = false;
                        break;
                    }
                }
            }
            if (possible)
            {
                possibleGames++;
                var id = -42;
                int.TryParse(new Regex(@"\d+").Match(line).Value, out id);
                possibleGameIds.Add(id);
            }
        }

        //IO.Print(string.Join(" ", possibleGameIds));
        var aggregate = possibleGameIds.Aggregate((a, b) => a + b);

        IO.Print("\n Amt of possible games: " + possibleGames);
        IO.Print("aggregate of possible ids: " + aggregate);

        void PutBallsInSack()
        {
            sack = new Dictionary<string, int>
            {
                ["red"] = 12,
                ["green"] = 13,
                ["blue"] = 14,
            };
        }
    }

    public void Part2()
    {
        
    }
}
