class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isalphanum(st):
            return ('0'<=st<='9') or ('a'<=st<='z')
        new_word=""
        for st in s :
            word=st.lower()
            if isalphanum(word):
                new_word+=word

        
        return new_word==new_word[::-1]
