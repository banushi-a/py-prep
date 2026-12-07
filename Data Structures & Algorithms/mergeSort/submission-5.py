# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        # this mutates pairs[s:e+1]
        def merge(pairs, s, m, e):
            out = []
            i, j = s, m+1
            while i <= m and j <= e:
                if pairs[i].key <= pairs[j].key:
                    out.append(pairs[i])
                    i += 1
                else:
                    out.append(pairs[j])
                    j += 1
            out += pairs[i:m+1]
            out += pairs[j:e+1]
            pairs[s:e+1] = out

        # this mutates pairs[s:e+1]
        def myMergeSort(pairs, s, e):
            # base case
            if e - s + 1 <= 1:
                return

            m = (e - s) // 2 + s
            myMergeSort(pairs, s, m)
            myMergeSort(pairs, m+1, e)

            merge(pairs, s, m, e)
        
        myMergeSort(pairs, 0, len(pairs)-1)
        return pairs



        