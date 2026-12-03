class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:    
        i = 0 
        j = 0 
        while i < 9 and j < 9: 
            flag = self.check_subarray(i,j,board)
            if flag == False:
                return False
            else: 
                j+= 3 
            if j > 6 and i < 6: 
                j = 0
                i+= 3      

        for i in range (9): 
            dic: dict[str,int] = {}
            for j in range (9): 
                if board[i][j] in dic and board[i][j] != ".": 
                    return False
                else: 
                    dic[board[i][j]] = 1
        for i in range (9): 
            dic: dict[str,int] = {}
            for j in range (9): 
                if board[j][i] in dic and board[j][i] != ".": 
                    return False
                else: 
                    dic[board[j][i]] = 1
        return True

    def check_subarray(self,row,col,List):
        dic: dict[str,int] = {}
        for i in range(row,row+3,1):  
            for j in range(col,col+3,1): 
                if List[i][j] in dic and List[i][j] != ".": 
                    return False
                else: 
                    dic[List[i][j]] = 1
        return True



