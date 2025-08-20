import sys
from collections import defaultdict


def branch_bound(graph: defaultdict[int, tuple[int, float]]):
    '''
    args:
        graph: the dict as adj list

    return:

    '''
    global_max_weight = -1
    best_path = []
    n = len(graph.keys())

    def upper_bound(current_u: int, visited: set):
        nonlocal global_max_weight, best_path, n

        remain_node_num = n-len(visited)  # up to this number of nodes can be reached
        available_edges = []  # store potential weights able to get from current node
        for v, weight in graph[current_u]:
            if v not in visited:
                available_edges.append(weight)
        for node in graph:
            if node not in visited:
                available_edges.extend(w for _, w in graph[node])
        # an optimistic upper bound
        available_edges.sort(reverse=True)

        return sum(available_edges[:remain_node_num])

    def dfs(current_u: int, visited: set, path: list, weight: float):
        nonlocal global_max_weight, best_path, n
        if weight > global_max_weight:
            global_max_weight = weight
            best_path = path.copy()
        upper = weight+upper_bound(current_u, visited)

        if upper <= global_max_weight:  # pruning
            return

        for v, weight_v in graph[current_u]:
            if v not in visited:
                visited.add(v)
                path.append(v)
                dfs(v, visited, path, weight+weight_v)
                # undo changes
                visited.remove(v)
                path.pop()

    for start in graph:  # try start from every node
        visited = {start}
        path = [start]
        dfs(start, visited, path, 0)

    return (global_max_weight, best_path)


def construct_adj_list(arr: list[int, int, float]):
    '''
    args:
        parsed text input
    return:
        graph: the adjacent list(dict)
        node: a set of all nodes
    '''
    graph = defaultdict(list)

    for u, v, weight in arr:
        graph[u].append((v, weight))
    return graph


def parse_input() -> list[int, int, float]:
    '''
    return:
        parsed text input to structured int and float
    '''
    lines = sys.stdin.read().strip().split('\n')
    arr = [list(map(str.strip, line.split(',')))for line in lines]
    for i in range(len(arr)):
        arr[i] = [int(arr[i][0]), int(arr[i][1]), float(arr[i][2])]
    return arr


if __name__ == '__main__':
    arr = parse_input()
    graph = construct_adj_list(arr)
    global_max_weight, best_path = branch_bound(graph)
    sys.stdout.write('\r\n'.join(list(map(str, best_path))) + '\r\n')
