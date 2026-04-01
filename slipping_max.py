
import heapq

def slipping_max(numbers, k):
    
    right = 0
    max_heap = []
    result = []
    

    while right < len(numbers):
        heapq.heappush(max_heap, (-numbers[right], right))
        
        left = right - k + 1
        
        while max_heap and max_heap[0][1] < left:
            heapq.heappop(max_heap)
            
        if right >= k - 1:
            result.append(-max_heap[0][0])
        
        right+=1 
            
            
    return result


n = int(input())
numbers = []
for _ in range(n):
    numbers.append(int(input()))
    
k = int(input())

print(slipping_max(numbers, k))