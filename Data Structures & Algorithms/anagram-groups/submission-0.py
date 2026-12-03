class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d1 = {}
        lst = []
        for word in strs:
            d={}
            for letter in word:
                if letter in d:
                    d[letter]+=1
                else:
                    d[letter]=1

            key = tuple(sorted(d.items()))

            if key in d1:
                d1[key].append(word)
            else:
                d1[key] = [word]

        return list(d1.values())




                


        