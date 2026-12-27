class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash = {}
        result = []
        for i in nums:
            if i in hash:
                hash[i] += 1
            else:
                hash[i] = 1
        sort_items = sorted(hash.items(), key=lambda x:x[1] , reverse=True)     
        for i, (key, value) in enumerate(sort_items):
            if i < k:
                result.append(key)     
        return result