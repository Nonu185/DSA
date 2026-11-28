class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        freq={}
        for i in range(len(nums)):
            need=target-nums[i]
            if need in freq:
                return [freq[need],i]
            freq[nums[i]]=i
        return -1

        