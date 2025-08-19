import sys
from collections import defaultdict


def parse_input():
    lines = sys.stdin.read().strip().split('\n')
    arr = [list(map(str.strip, line.split(',')))for line in lines]
    for i in range(len(arr)):
        arr[i] = [int(arr[i][0]), int(arr[i][1]), float(arr[i][2])]
    return arr
def construct_adj_list(arr):
    
    return

if __name__ == '__main__':
    parse_input()
