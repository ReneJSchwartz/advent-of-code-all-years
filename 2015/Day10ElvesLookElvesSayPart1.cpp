#include <iostream>
#include <string>

int main()
{
    std::string input = "11";
    std::string newStr = "";

    for (int k = 0; k < 4; ++k)
    {
        newStr = "";
        char curChar = 'a';
        char prevChar = 'a';
        int count = 0;
        for (int i = 0; i < input.length(); ++i)
        {
            if (i == 0)
            {
                curChar = input[0];
                count++;
                continue;
            }
            
            prevChar = curChar;
            curChar = input[i];
            
            if (curChar != prevChar)
            {
                newStr += (char)(48 + count);
                newStr += prevChar;
                count = 1;
            }
            else if (curChar == prevChar)
            {
                count++;  
            }
        }
        newStr += (char)(48 + count);
        newStr += curChar;
        input = newStr;
        //std::cout << input << "\n";
    }
    
    std::cout << input.length() << "\n";
}
