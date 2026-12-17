class Solution:
    def threeSumClosest(self, A, B):
        A.sort()
        close_sum = None
        
        for i in range(len(A)):
            
            j = i+1
            k = len(A)-1
            
            while j<k:
                curr_sum = A[i] + A[j] + A[k]

                if not close_sum:
                    close_sum = curr_sum
                else:
                    if abs(curr_sum-B)<abs(close_sum-B):
                        close_sum = curr_sum  
                    
                if curr_sum >  B:
                    k -= 1
                elif curr_sum <  B:
                    j += 1
                else:
                    return close_sum
                    
        return close_sum


if __name__ == "__main__":
    A = [1, 2, 3, 4, 5]
    B = 10
    print(Solution().threeSumClosest(A, B))