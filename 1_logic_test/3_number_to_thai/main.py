"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:
    
    def to_thai_num(self, number: int) -> str:
        if number == 1:
            return "หนึ่ง"
        elif number == 2:
            return "สอง"
        elif number == 3:
            return "สาม"
        elif number == 4:
            return "สี่"
        elif number == 5:
            return "ห้า"
        elif number == 6:
            return "หก"
        elif number == 7:
            return "เจ็ด"
        elif number == 8:
            return "แปด"
        elif number == 9:
            return "เก้า"

    def number_to_thai(self, number: int) -> str:
        if number < 0:
            return "number can not less than 0"
        
        if number >= 10000000:
            return "number can not greater than 10_000_000"
        
        length = len(str(number))
        result = ""
        
        for i in range(length):
            if(str(number)[i] == "0"):
                pass
            else:
                place = length - i
                
                if place == 1:
                    if str(number)[i] == "1" and length > 1:
                        result += "เอ็ด"
                    else:
                        result += self.to_thai_num(int(str(number)[i]))
                elif place == 2:
                    result += self.to_thai_num(int(str(number)[i])) + "สิบ"
                elif place == 3:
                    result += self.to_thai_num(int(str(number)[i])) + "ร้อย"
                elif place == 4:
                    result += self.to_thai_num(int(str(number)[i])) + "พัน"
                elif place == 5:
                    result += self.to_thai_num(int(str(number)[i])) + "หมื่น"
                elif place == 6:
                    result += self.to_thai_num(int(str(number)[i])) + "แสน"
                elif place == 7:
                    result += self.to_thai_num(int(str(number)[i])) + "ล้าน"
            
        return result
            
if __name__ == "__main__":
    number = int(input("ใส่ตัวเลข: "))
    result = Solution().number_to_thai(number)
    print(result)
        