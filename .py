# print("sahil")
# print("hello world","my age is 23")

# name="sahil"
# age=23
# price=2500
# print(name,age,price)
# print("my name is :",name) 

from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)

    while queue:
        node=queue.popleft()
        print(node,end="")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

graph={
    'A':['B',  'C'],
    'B':['D','E'],
    'C':['F'],
    'D':[],
    'E':[],
    'F':[],
}   

print("BFS Traversal:")
bfs(graph,'A')