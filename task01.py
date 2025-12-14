import heapq
from helpers.generate_list import generate_random_list

LOWER_BOUND = 0
UPPER_BOUND = 12
LIST_SIZE = 10

def min_cost_cables_connection(cables):
    heapq.heapify(cables)
    print("Initial heap of cables:", cables)
    total_cost = 0
    
    while len(cables) > 1:
        first_cable = heapq.heappop(cables)
        print("First cable selected:", first_cable)
        second_cable = heapq.heappop(cables)
        print("Second cable selected:", second_cable)
        connecting_cost = first_cable + second_cable
        print("Connecting cost:", connecting_cost)
        total_cost += connecting_cost
        print("Total cost so far:", total_cost)
        
        heapq.heappush(cables, connecting_cost)
        print("Cables after connecting:", cables)
    
    return total_cost

def main():
    try:
        cables = generate_random_list(LIST_SIZE, LOWER_BOUND, UPPER_BOUND)
        print("Input length of cables:", cables)
        print("Minimum total cost of cables connecting:", min_cost_cables_connection(cables.copy()))
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()