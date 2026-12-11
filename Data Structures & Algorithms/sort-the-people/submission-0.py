class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        #create some type of dictionary that maps heights to the names on the same index
        mapper = {}
        res = []
        for i in range(len(heights)):
            mapper[heights[i]]= names[i]
        while (len(mapper) > 0):
            res.append(mapper[max(mapper)])
            del mapper[max(mapper)]
        return res