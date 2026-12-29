from collections import Counter
from typing import List


class Solution:

  def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    if not nums or k <= 0:
      return []

    count = Counter(nums)
    freq = [[] for _ in range(len(nums) + 1)]

    for num, c in count.items():
      freq[c].append(num)

    res = []
    for i in range(len(freq) - 1, 0, -1):
      for num in freq[i]:
        res.append(num)
        if len(res) == k:
          return res

    return res

        