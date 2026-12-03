class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letter_count = {}
        for i in s:
            if i not in letter_count:
                letter_count[i]=1
            else:
                letter_count[i]+=1

        letter_count2 = {}
        for j in t:
            if j not in letter_count2:
                letter_count2[j]=1
            else:
                letter_count2[j]+=1

        if letter_count == letter_count2:
            return True
        
        return False
