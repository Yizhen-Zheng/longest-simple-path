import sys
from collections import defaultdict


def brute_force(graph: defaultdict[int, tuple[int, float]], nodes: set[int]):
    '''
    brute-force solution: enumerate all possible combinations and find best path
    '''
    max_len = float('-inf')
    best_path = {}  # store value like cur:next

    def dfs(cur_node: int, cur_path: dict, cur_len: float):
        nonlocal max_len, best_path
        # update global max record
        if cur_len > max_len:
            max_len = cur_len
            best_path = cur_path.copy()
        for neighbor, distance in graph[cur_node]:
            if neighbor not in cur_path:
                cur_path[cur_node] = neighbor
                cur_path[neighbor] = None
                dfs(neighbor, cur_path, cur_len+distance)
                # backtrack
                cur_path[cur_node] = None
                del cur_path[neighbor]

    for start in graph.keys():
        path = {start: None}
        dfs(start, path, 0)
    return max_len, best_path


def construct_adj_list(arr: list[int, int, float]) -> list[defaultdict[int, tuple[int, float]], set[int]]:
    '''
    args:
        parsed text input
    return:
        graph: the adjacent list(dict)
        node: a set of all nodes
    '''
    graph = defaultdict(list)
    nodes = set()
    for origin, destination, weight in arr:
        nodes.add(origin)
        nodes.add(destination)
        graph[origin].append((destination, weight))
    return (graph, nodes)


def parse_input() -> list[int, int, float]:
    '''
    return:
        parsed text input
    '''
    lines = sys.stdin.read().strip().split('\n')
    arr = [list(map(str.strip, line.split(',')))for line in lines]
    for i in range(len(arr)):
        arr[i] = [int(arr[i][0]), int(arr[i][1]), float(arr[i][2])]
    return arr


def parse_path(path: dict[int, int]):
    '''
    args:
        path dict {from:to}, the last station points to None
    return:
        the list to traverse in order
    '''
    ans = []
    start = list(path.keys())[0]
    while start:
        ans.append(start)
        start = path[start]
    return ans


if __name__ == '__main__':
    arr = parse_input()
    # solution 1: brute-force
    graph, nodes = construct_adj_list(arr)
    max_len, path = brute_force(graph, nodes)
    ans = parse_path(path)
    print('\r\n'.join(list(map(str, ans))))
