class Solution:
    def isPalindrome(self, s: str) -> bool:      
        alNum = []

        for char in s:
            if char.isalnum():
                alNum.append(char.lower())
        return alNum == alNum[::-1]


        