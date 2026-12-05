
import sys
from collections import deque

def can_make(a, b, n, x):

    if x == 1:
        return any(u != 0 or v != 0 for u, v in zip(a, b))

    need = x * (x - 1) // 2 + 1

    if need > n:
        return False

    source = 0
    right = n + 1
    special = n + x
    sink = n + x + 1

    total = sink + 1

    graph = [[] for _ in range(total)]
    to = []
    cap = []

    def add_edge(u, v, c):
        e = len(to)

        to.append(v)
        cap.append(c)
        graph[u].append(e)

        to.append(u)
        cap.append(0)
        graph[v].append(e + 1)


    for i in range(n):
        u = a[i]
        v = b[i]
        node = i + 1

        add_edge(source, node, 1)

        if u < x - 1:
            add_edge(node, right + u, 1)

        if v < x - 1 and v != u:
            add_edge(node, right + v, 1)

        if u != 0 or v != 0:
            add_edge(node, special, 1)

   
    for i in range(x - 1):
        add_edge(right + i, sink, x - 1 - i)

    
    add_edge(special, sink, 1)

   
    flow = 0

    while flow < need:

        level = [-1] * total
        level[source] = 0

        q = deque([source])

        while q:
            u = q.popleft()

            for e in graph[u]:
                v = to[e]

                if cap[e] > 0 and level[v] == -1:
                    level[v] = level[u] + 1
                    q.append(v)

        if level[sink] == -1:
            break

        ptr = [0] * total

        
        stack = [source]
        path = []

        while stack and flow < need:

            u = stack[-1]

            if u == sink:
                for e in path:
                    cap[e] -= 1
                    cap[e ^ 1] += 1

                flow += 1

                stack = [source]
                path = []
                continue

            while ptr[u] < len(graph[u]):
                e = graph[u][ptr[u]]

                if cap[e] > 0 and level[to[e]] == level[u] + 1:
                    break

                ptr[u] += 1

            if ptr[u] == len(graph[u]):
                stack.pop()

                if path:
                    path.pop()

                    if stack:
                        ptr[stack[-1]] += 1

            else:
                e = graph[u][ptr[u]]
                path.append(e)
                stack.append(to[e])

    return flow == need


def solve():
    input = sys.stdin.readline

    t = int(input())

    for _ in range(t):
        n = int(input())

        a = list(map(int, input().split()))
        b = list(map(int, input().split()))

       
        low = 0
        high = 1

        while (high + 1) * high // 2 + 1 <= n:
            high += 1

        if any(u != 0 or v != 0 for u, v in zip(a, b)):
            low = 1

        while low < high:
            mid = (low + high + 1) // 2

            if can_make(a, b, n, mid):
                low = mid
            else:
                high = mid - 1

        print(low)


solve()
