class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashmap={}
        for i in nums:
            if i in hashmap:
                continue
            else:
                hashmap[i] = 0
        

        # going left and right from the number if consecutive then if obnce seen that number will definitely appear in others also so toom much work eg for 4,1 rework
        maxlen = 0
        for i in range(len(nums)):
            currmin=nums[i]-1
            currmax=nums[i]+1
            a=0
            b=0
            while a>-len(nums):
                if currmin in hashmap and hashmap[currmin]==0:
                    a-=1
                    hashmap[currmin]=1
                    currmin=currmin-1    
                else:
                    break

            while b<len(nums):
                if currmax in hashmap and hashmap[currmax]==0:
                    b+=1
                    hashmap[currmax]=1
                    currmax=currmax+1 
                else:
                    break

            print(a,b)
            
            maxlen = max(maxlen, b-a+1)

        return maxlen