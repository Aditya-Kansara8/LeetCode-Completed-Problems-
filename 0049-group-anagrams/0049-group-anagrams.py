class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        groups = defaultdict(list)

        for n in strs:
            key = "".join(sorted(n))
            groups[key].append(n)
        return groups.values()