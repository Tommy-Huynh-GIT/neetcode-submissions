class Solution:
    def isPalindrome(self, s: str) -> bool:
        #cut in half check, reverse the string and check if same as 
        #other half 
        clean_string = "".join(ch.lower() for ch in s if ch.isalnum())
        #wasitacaroracatisaw

        if(clean_string == clean_string[::-1]):
            return True
        return False