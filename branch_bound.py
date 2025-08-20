import sys
from collections import defaultdict


def branch_bound(graph: defaultdict[int, tuple[int, float]], nodes: set[int], max_weight):
    '''

    '''
    global_max_weight = -1
    best_path = []
    n = len(nodes)

    def upper_bound(current_u: int, visited: set):
        nonlocal global_max_weight, best_path, n

        remain_node_num = n-len(visited)  # up to this number of nodes can be reached
        available_edges = []  # store potential weights able to get from current node
        for v, weight in graph[current_u]:
            if v not in visited:
                available_edges.append(weight)
        for node in nodes:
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

    for start in nodes:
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
    nodes = set()
    max_weight = defaultdict(float)

    for u, v, weight in arr:
        nodes.add(u)
        nodes.add(v)
        graph[u].append((v, weight))
        max_weight[u] = max(max_weight[u], weight)
    return (graph, nodes, max_weight)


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


if __name__ == '__main__':
    arr = parse_input()
    graph, nodes, max_weight = construct_adj_list(arr)
    global_max_weight, best_path = branch_bound(graph, nodes, max_weight)
    sys.stdout.write('\r\n'.join(list(map(str, best_path))))
