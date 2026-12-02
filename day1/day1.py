import heapq
from collections import defaultdict

def read_input(file):
    with open(file) as f:
        input = [int(line.strip()) for line in f]
    return input

def part1(input):
    heap = []
    freq = defaultdict(int)
    for num in input:
        freq[num] += 1
    for num in freq:
        heapq.heappush(heap, (freq[num], num))
        if len(heap) > 3:
            heapq.heappop(heap)
    ans = 1
    while heap:
        ans *= heapq.heappop(heap)[1]
    return ans

def part2(input):
    heap = []
    freq = defaultdict(int)
    for num in input:
        freq[num] += 1
    for num in freq:
        heapq.heappush(heap, (-freq[num], num))
        if len(heap) > 3:
            heapq.heappop(heap)
    ans = 1
    while heap:
        ans *= heapq.heappop(heap)[1]
    return ans

def main():
    input = read_input('day1.txt')
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))

main()