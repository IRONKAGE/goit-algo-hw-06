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

# Додавання часу між станціями 2хв (Ваги ребер):
def add_weighted_line(graph, line):
    for i in range(len(line) - 1):
        graph.add_edge(line[i], line[i+1], weight=2)

for line in [red_line, blue_line, green_line]:
    add_weighted_line(G, line)

# Додавання пересадок 5хв (Ваги ребер):
G.add_edge("Майдан Незалежності", "Хрещатик", weight=5)
G.add_edge("Площа Українських Героїв", "Палац спорту", weight=5)
G.add_edge("Театральна", "Золоті ворота", weight=5)

def dijkstra(graph, start):
    distances = {node: float('infinity') for node in graph.nodes}
    distances[start] = 0
    unvisited = list(graph.nodes)
    previous_nodes = {node: None for node in graph.nodes}

    while unvisited:
        current_node = min(unvisited, key=lambda node: distances[node])
        
        if distances[current_node] == float('infinity'):
            break

        for neighbor in graph.neighbors(current_node):
            weight = graph[current_node][neighbor]['weight']
            distance = distances[current_node] + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_node

        unvisited.remove(current_node)
    
    return distances, previous_nodes

# Приклад використання:
start_node = "Академмістечко"
target_node = "Палац 'Україна'"
distances, previous_nodes = dijkstra(G, start_node)

path = []
current = target_node
while current:
    path.append(current)
    current = previous_nodes[current]
path.reverse()

print(f"Найкоротший шлях за Дейкстром від {start_node} до {target_node}:")
print(f"Маршрут: {' -> '.join(path)}")
print(f"Загальний час у дорозі: {distances[target_node]} хвилин")

all_shortest_paths = dict(nx.all_pairs_dijkstra_path_length(G))
print(f"\nПриклад відстаней для станції 'Золоті ворота':")
for target, dist in list(all_shortest_paths['Золоті ворота'].items())[:5]:
    print(f"До {target}: {dist} хв")
