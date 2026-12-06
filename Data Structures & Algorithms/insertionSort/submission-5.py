# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        out = []

        for i in range(len(pairs)):
            j = i - 1
            # do the insertion
            while j >= 0 and pairs[j].key > pairs[j+1].key:
                # swap if we aren't inserted fully yet
                temp = pairs[j]
                pairs[j] = pairs[j+1]
                pairs[j+1] = temp
                j -= 1
            out.append(deepcopy(pairs))
        
        return out