import sys
from collections import defaultdict


def tabulation(n, adj: dict[int, list[tuple[int, float]]]):
    '''
    tabulation solution with bitmask
    a dict dp table is more easy to understand
    is using idx instead of original station id 
    '''
    # mask: column, represents visited / unvisited nodes
    # u: row, represents end at node u
    dp = {}
    parent = {}  # for reconstruct path
    for node in (list(adj.keys())):  # node now is also 0 based
        mask = 1 << node
        dp[(mask, node)] = 0  # only i node visited, and ends at i(single node path)
        parent[(mask, node)] = None

    max_weight = 0
    best_end = None
    # iterate DP table
    for mask in range(1, 1 << n):  # for every potential path(one node ~ all nodes)
        for u in range(n):  # ends with node u
            if not (mask & (1 << u)):  # only select paths that contains u
                continue
            if (mask, u) not in dp:  # initialize
                dp[(mask, u)] = -1

            for v, weight in adj[u]:  # extend to neighbor
                if mask & (1 << v):  # already visited
                    continue
                new_mask = mask | (1 << v)  # add v to visited
                new_weight = dp[(mask, u)]+weight  # add weight uv
                # update value in the grid (new_mask,v)(ends with v)
                if (new_mask, v) not in dp or dp[(new_mask, v)] < new_weight:
                    dp[(new_mask, v)] = new_weight  # update to max possible val
                    parent[(new_mask, v)] = (mask, u)  # update path if it's the optimized one
                # update global best
                if new_weight > max_weight:
                    max_weight = new_weight
                    best_end = (new_mask, v)
    return (best_end, max_weight, parent)


def reconstruct_path(parent: dict[tuple[int, int], tuple[int, int]], end: tuple[int, int], idx_to_id: dict[int, int]):
    '''
    args:
        the parent dictionary
    return:
        array of station ID
    '''
    path = []
    cur = end  # pointer
    while cur != None:
        _, v = cur
        v_id = idx_to_id[v]  # convert idx to id
        path.append(v_id)
        cur = parent[cur]  # to to previous one
    return path[::-1]


def construct_zero_based_adj_list(edges: list[int, int, float]):
    '''
    args:
        edges: A list of edges, e.g., [[1, 2, 8.54], [2, 3, 3.11]]

    returns:
        A tuple containing:
        - n (int): The number of unique nodes.
        - adj (dict): An adjacency list where adj[u] = [(v, weight), ...].
        - id_to_idx (dict): A mapping from original station ID to zero-based index.
        - idx_to_id (dict): A mapping from zero-based index back to original station ID.
    '''
    nodes = set()
    for start, end, _ in edges:
        nodes.add(start)
        nodes.add(end)
    sorted_nodes = sorted(list(nodes))

    id_to_idx = {node_id: i for i, node_id in enumerate(sorted_nodes)}
    idx_to_id = {i: node_id for i, node_id in enumerate(sorted_nodes)}

    n = len(nodes)
    adj = {i: [] for i in range(n)}  # the graph used as adjacent list
    for start, end, dist in edges:
        # map station id into index, in cases there're any arbitrary id
        u, v = id_to_idx[start], id_to_idx[end]
        adj[u].append((v, dist))

    return n, adj, id_to_idx, idx_to_id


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
    n, adj, id_to_idx, idx_to_id = construct_zero_based_adj_list(arr)
    best_end, max_weight, parent = tabulation(n, adj)
    # reconstruct and convert path indices back to original station IDs for output.
    path = reconstruct_path(parent, best_end, idx_to_id)
    sys.stdout.write('\r\n'.join(map(str, path)) + '\r\n')
