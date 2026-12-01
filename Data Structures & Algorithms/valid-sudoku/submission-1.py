class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for arr in board:
            hashmap = {}
            for x in arr:
                if x != "." :
                    if x in hashmap:
                        return False
                    hashmap[x] = True
            
        for i in range(0, 9):
            hashmap = {}
            for arr in board:
                if arr[i] != "." :
                    if arr[i] in hashmap:
                        return False
                    hashmap[arr[i]] = True
        
        hashmap = {}
        for i in range(0, 9):
            for j in range(0, 9):
                x = board[i][j]
                section = str(math.floor(i/3)) + "-" + str(math.floor(j/3))
                if x != "." :
                    hMap = hashmap.get(section, {})
                    if x in hMap:
                        return False
                    hMap[x] = True
                    hashmap[section] = hMap
        
        return True