import networkx as nx

G = nx.Graph()
red_line = ["Академмістечко", "Житомирська", "Святошин", "Нивки", "Берестейська", 
            "Шулявська", "Політехнічний інститут", "Вокзальна", "Університет", "Театральна", 
            "Хрещатик", "Арсенальна", "Дніпро"]
blue_line = ["Теремки", "Іподром", "Виставковий центр", "Васильківська", "Голосіївська", 
            "Деміївська", "Либідська", "Палац 'Україна'", "Олімпійська", "Площа Українських Героїв", 
            "Майдан Незалежності", "Поштова площа", "Контрактова площа"]
green_line = ["Сирець", "Дорогожичі", "Лук'янівська", "Золоті ворота", "Палац спорту", 
            "Кловська", "Печерська", "Звіринецька"]

for line in [blue_line, red_line, green_line]:
    for i in range(len(line) - 1):
        G.add_edge(line[i], line[i+1])

G.add_edges_from([
    ("Майдан Незалежності", "Хрещатик"),
    ("Площа Українських Героїв", "Палац спорту"),
    ("Театральна", "Золоті ворота")
])

def dfs_path(graph, start, goal):
    stack = [(start, [start])]
    visited = set()
    while stack:
        (vertex, path) = stack.pop()
        if vertex not in visited:
            if vertex == goal:
                return path
            visited.add(vertex)
            for neighbor in reversed(list(graph.neighbors(vertex))):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    return None

def bfs_path(graph, start, goal):
    queue = [(start, [start])]
    visited = {start}
    while queue:
        (vertex, path) = queue.pop(0)
        if vertex == goal:
            return path
        for neighbor in graph.neighbors(vertex):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    return None

# Приклад використання:
start, end = "Звіринецька", "Палац 'Україна'"
dfs_res = dfs_path(G, start, end)
bfs_res = bfs_path(G, start, end)

print(f"Шлях DFS (глибина): {' -> '.join(dfs_res)}")
print(f"\nШлях BFS (ширина): {' -> '.join(bfs_res)}")
