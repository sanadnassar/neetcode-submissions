class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        for num in nums:
            if (num in map):
                map[num] += 1
            else:
                map[num] = 1
            
        output = []
        sorted_map = dict(sorted(map.items(), key=lambda item: item[1], reverse=True))
        i = 0
        for val in sorted_map:
            output.append(val)
            i += 1
            if (i == k):
                break
        
        return output
            