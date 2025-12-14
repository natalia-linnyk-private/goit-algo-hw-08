import heapq
import random
from helpers.generate_list import generate_random_list

LOWER_BOUND = 0
UPPER_BOUND = 50
LIST_SIZE = 5
COUNT_OF_LISTS = 3

def merge_k_lists(lists):
    min_heap = []
    [heapq.heappush(min_heap, value) for l in lists for value in l]
    print("Initial min-heap of all elements:", min_heap)
    
    merged_list = []
    while min_heap:
        smallest = heapq.heappop(min_heap)
        print("Smallest element extracted:", smallest)
        merged_list.append(smallest)
        print("Merged list so far:", merged_list)
    
    return merged_list

def main():
    try:
        lists = []
        for _ in range(COUNT_OF_LISTS):
            random_list = generate_random_list(LIST_SIZE, LOWER_BOUND, UPPER_BOUND)
            lists.append(random_list)
        
        print("All generated lists:", lists)
        merged_list = merge_k_lists(lists)
        print("Merged sorted list:", merged_list)
    except Exception as e:
        print(f"An error occurred: {e}")
        
if __name__ == "__main__":
    main()