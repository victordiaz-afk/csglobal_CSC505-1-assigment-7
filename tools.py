
from graph import MatrixGraph         
from graph_list import GraphList
from datetime import datetime
import random



def breadth_first_search_list(adj, start=0):
    n = len(adj)
    if start < 0 or start >= n:
        raise ValueError("start out of range")

    seen = [False] * n
    order = []
    queue = [start]
    seen[start] = True
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        order.append(u)
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                queue.append(v)
    return order

def depth_first_search_list(adj, start=0):
    n = len(adj)
    if start < 0 or start >= n:
        raise ValueError("start out of range")

    seen = [False] * n
    order = []
    stack = [start]
    while stack:
        u = stack.pop()
        if seen[u]:
            continue
        seen[u] = True
        order.append(u)
        for v in reversed(adj[u]): 
            if not seen[v]:
                stack.append(v)
    return order

def breadth_first_search_matrix(matrix, start=0):
    n = len(matrix)
    if start < 0 or start >= n:
        raise ValueError("start out of range")

    seen = [False] * n
    order = []
    queue = [start]
    seen[start] = True
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        order.append(u)
        for v in range(n):
            if matrix[u][v] and not seen[v]:
                seen[v] = True
                queue.append(v)
    return order

def depth_first_search_matrix(matrix, start=0):
    n = len(matrix)
    if start < 0 or start >= n:
        raise ValueError("start out of range")

    seen = [False] * n
    order = []
    stack = [start]
    while stack:
        u = stack.pop()
        if seen[u]:
            continue
        seen[u] = True
        order.append(u)
        for v in range(n - 1, -1, -1):
            if matrix[u][v] and not seen[v]:
                stack.append(v)
    return order

