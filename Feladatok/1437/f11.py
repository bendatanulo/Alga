class Solution(object):
    def kLengthApart(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        distance = True
        n = len(nums)

        for i in range(n):
            if nums[i] == 1:
                if k == 0:
                    distance = True
                
                for y in range(i + 1, i + k + 1):
                    if y >= n or nums[y] == 0:
                        distance = True
                    else:
                        distance = False
                        return distance

        return distance