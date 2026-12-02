def read_input(file):
    with open(file) as f:
        input = f.read().strip()
    return input

def get_dist(a, b):
    if a == b:
        return 6
    return (b - a) % 6

def part1(program, waypoints):
    current_pos = 0
    total_dist = 0
    for waypoint in program:
        waypoint_num = waypoints[waypoint]
        total_dist += get_dist(current_pos, waypoint_num)
        current_pos = waypoint_num
    return total_dist

def part2(program, waypoints):
    freq = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
    waypoints_list = ['r', 'o', 'y', 'g', 'b', 'v']
    current_pos = 0
    total_dist = 0
    for waypoint in program:
        freq[waypoint] += 1
    for _ in range(len(program)):
        idx = current_pos
        while freq[waypoints_list[idx]] == 0:
            idx = (idx - 1) % 6
        freq[waypoints_list[idx]] -= 1
        total_dist += get_dist(current_pos, idx)
        current_pos = idx
    return total_dist

def main():
    program = read_input('day2.txt')
    waypoints = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    print("Part 1:", part1(program, waypoints))
    print("Part 2:", part2(program, waypoints))

main()