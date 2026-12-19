class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        length = len(strs)
        for i in range(0,length):
            count = [0]*26
            for c in strs[i]:
                count[ord(c)- ord('a')] += 1

            key = tuple(count)
            if key not in result:
                result[key] = []
            result[key].append(strs[i])

        return list(result.values())

        