class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        r1, r2 = 0, len(matrix)
        row_found = -1

        while r1 < r2:
            r_mid = int((r2+r1) / 2)
            print(r1, r2, r_mid)
            if target == matrix[r_mid][0]:
                return True
            elif target > matrix[r_mid][0]:
                if r_mid + 1 < len(matrix):
                    if matrix[r_mid][0] <= target < matrix[r_mid+1][0]:
                        row_found = r_mid
                        break
                    else:
                        r1 = r_mid + 1
                else:
                    row_found = r_mid
                    break
            else:
                if r_mid - 1 >= 0:
                    r2 = r_mid - 1
                else:
                    r2 = r_mid
                
        row_found = int((r1 + r2) / 2)
        print(row_found)
        if row_found > -1:
            l, r = 0, len(matrix[row_found])-1
            arr = matrix[row_found]

            while l <= r:        
                mid = int((l+r) / 2)
                # print(l, r, mid)
                if target == arr[mid]:
                    return True
                elif target > arr[mid]:
                    l = mid + 1
                else:
                    r = mid - 1

        return False
