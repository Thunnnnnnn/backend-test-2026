"""
เขียบนโปรแกรมแปลงตัวเลยเป็นตัวเลข roman

[Input]
number: list of numbers

[Output]
roman_text: roman number

[Example 1]
input = 101
output = CI

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_roman(self, number: int) -> str:
        place_values = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]
        if number <= 0:
            return "number can not less than 0"
        result = ""
        for value, numeral in place_values:
            while number >= value:
                result += numeral
                number -= value
        return result
    
if __name__ == "__main__":
    number = int(input("ใส่ตัวเลข: "))
    result = Solution().number_to_roman(number)
    print(result)
