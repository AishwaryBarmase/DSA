class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        str_digits = ""
        new_list = []
        for i in digits:
            str_digits += str(i) 
        
        str_sum = str(int(str_digits) + 1)

        for i in str_sum:
            new_list.append(int(i))

        return new_list
