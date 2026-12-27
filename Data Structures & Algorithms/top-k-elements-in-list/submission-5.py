class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        sort = sorted(freq.items(), key = lambda x:x[1], reverse = True)
        result = []
        for num, count in sort[:k]:
            result.append(num)
        return result

        
            