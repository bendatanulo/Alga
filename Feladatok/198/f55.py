class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hossz = len(nums)
        
        if hossz == 1:
            return nums[0]
        
        if hossz == 2:
            return max(nums[0], nums[1])
        
        elozo = nums[0]
        akt = max(nums[0], nums[1])
        
        for i in range(2, hossz):
            slave = akt
            akt = max(nums[i] + elozo, akt)
            elozo = slave
            
        return akt