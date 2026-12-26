class Solution:
    def isPalindrome(self, s: str) -> bool:
       def isalphanum(st):
            return ('0'<=st<='9') or ('a'<=st<='z')

       left,right=0,len(s)-1
       while left<right:
            while left<right and not isalphanum(s[left].lower()):
                left+=1
            while left<right and not isalphanum(s[right].lower()):
                right-=1

            if s[left].lower()!=s[right].lower():
                return False

            left+=1
            right-=1

       return True
