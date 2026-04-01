"""
Нам нужно каждый раз брать из кучи два наименьших числа и складывать, прибавлять 
счетчик времени, затем снова класть результат обратно в кучу    
    """
    
    
import heapq

def fast_sum(numbers):
    heapq.heapify(numbers)
    total_time = 0
    
    while len(numbers) > 1:
        
        first_min = heapq.heappop(numbers)
        second_min = heapq.heappop(numbers)
        
        current_sum = first_min + second_min
        total_time += current_sum
    
        heapq.heappush(numbers, current_sum)
    
    return total_time

n = int(input())

numbers = []
for i in range(n):
    numbers.append(int(input()))
    
print(fast_sum(numbers))