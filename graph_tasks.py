#ЗАДАНИЕ 2
adj_matrix = [
    [0, 1, 1],
    [0, 0, 1],
    [0, 0, 0]
]

inc_matrix = [
    [1, 1, 0],   # вершина 0
    [-1, 0, 1],  # вершина 1
    [0, -1, -1]  # вершина 2
]

adj_list = {
    0: [1, 2],
    1: [2],
    2: []
}

edge_list = [(0, 1), (0, 2), (1, 2)]

#ЗАДАНИЕ 3
def get_out_edges(graph, graph_type, vertex):
    edges = []
    
    if graph_type == "adj_list":
        if vertex in graph:
            for v in graph[vertex]:
                edges.append((vertex, v))

    elif graph_type == "adj_matrix":
        if vertex < len(graph):
            for j in range(len(graph[vertex])):
                if graph[vertex][j] == 1:
                    edges.append((vertex, j))

    elif graph_type == "inc_matrix":
        if vertex < len(graph):
            for e in range(len(graph[0])):
                if graph[vertex][e] == 1: # Ищем начало дуги
                    for v in range(len(graph)):
                        if graph[v][e] == -1: # Ищем конец дуги
                            edges.append((vertex, v))

    elif graph_type in ["edge_list", "ordered_edge_list"]:
        for u, v in graph:
            if u == vertex:
                edges.append((u, v))

    return edges

#ЗАДАНИЕ 4
def convert_graph(graph, from_type, to_type):
    edges = []
    num_vertices = 0

    #Извлекаем дуги и определяем количество вершин
    if from_type == "adj_matrix":
        num_vertices = len(graph)
        for i in range(num_vertices):
            for j in range(len(graph[i])):
                if graph[i][j] == 1:
                    edges.append((i, j))

    elif from_type == "adj_list":
        num_vertices = len(graph)
        for u in graph:
            for v in graph[u]:
                edges.append((u, v))

    elif from_type == "edge_list":
        if graph:
            num_vertices = max(max(u, v) for u, v in graph) + 1
            edges = graph.copy()
            
    elif from_type == "inc_matrix":
        num_vertices = len(graph)
        num_edges = len(graph[0]) if num_vertices > 0 else 0
        for e in range(num_edges):
            u, v = -1, -1
            for row in range(num_vertices):
                if graph[row][e] == 1: u = row
                if graph[row][e] == -1: v = row
            if u != -1 and v != -1:
                edges.append((u, v))

    #Формируем новое представление
    if to_type == "adj_matrix":
        matrix = [[0] * num_vertices for _ in range(num_vertices)]
        for u, v in edges:
            matrix[u][v] = 1
        return matrix

    elif to_type == "adj_list":
        #Инициализируем пустые списки для всех вершин
        adj = {i: [] for i in range(num_vertices)}
        for u, v in edges:
            adj[u].append(v)
        return adj

    elif to_type == "edge_list":
        return edges

    elif to_type == "inc_matrix":
        m = len(edges)
        matrix = [[0] * m for _ in range(num_vertices)]
        for i, (u, v) in enumerate(edges):
            matrix[u][i] = 1
            matrix[v][i] = -1
        return matrix


if __name__ == "__main__":
    print("Задание 3 (Исходящие из 0):")
    print(f"Матрица смежности: {get_out_edges(adj_matrix, 'adj_matrix', 0)}")
    print(f"Матрица инцидентности: {get_out_edges(inc_matrix, 'inc_matrix', 0)}")

    print("\nЗадание 4 (Конвертация):")
    new_adj = convert_graph(inc_matrix, "inc_matrix", "adj_list")
    print(f"Из инцидентности в список смежности: {new_adj}")#Проверка конвертации из инцидентности в список смежности
    new_inc = convert_graph(adj_list, "adj_list", "inc_matrix")
    print(f"Из списка смежности в инцидентность: {new_inc}")#Проверка на сохранение структуры
