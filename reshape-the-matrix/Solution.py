class Solution:
    def matrixReshape(self, mat: List[List[int]], r: int, c: int) -> List[List[int]]:
        # if r * c != len(mat) * len(mat[0]):
        #     return mat
        # res = [[0 for _ in range(c)] for _ in range(r)]

        # k = l = 0
        # for i in range(0, r):
        #     for j in range(0, c):
        #         res[i][j] = mat[k][l]
        #         if l < len(mat[0]) - 1:
        #             l += 1
        #         elif k < len(mat) - 1:
        #             k += 1
        #             l = 0
        # return res
        og_r, og_c = len(mat), len(mat[0])
        if r * c != og_r * og_c:
            return mat
            
        res = [[0] * c for _ in range(r)]
        for idx in range(r * c):
            res[idx // c][idx % c] = mat[idx // og_c][idx % og_c]
            
        return res