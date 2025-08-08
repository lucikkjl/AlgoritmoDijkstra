import heapq # Importa a biblioteca heapq para usar uma fila de prioridade

def dijkstra(graph, start_node): # Função algoritmo de Dijkstra
    """
    Implementa o algoritmo de Dijkstra para encontrar o caminho mais curto
    a partir de um nó inicial em um grafo.

    Args:
        graph (dict): Um dicionário que representa o grafo.
                      As chaves são os nós e os valores são outros dicionários
                      com os vizinhos e os pesos das arestas.
                      Ex: {'A': {'B': 3, 'C': 2}}
        start_node (str): O nó de partida do algoritmo.

    Returns:
        tuple: Uma tupla contendo:
               - distances (dict): Dicionário com as distâncias mais curtas de
                 start_node para cada outro nó.
               - predecessors (dict): Dicionário que armazena o predecessor de
                 cada nó no caminho mais curto.
    """
    # Inicializa as distâncias com infinito para todos os nós, exceto o de partida
    distances = {node: float('inf') for node in graph}
    distances[start_node] = 0

    # Inicializa um dicionário para rastrear o caminho mais curto
    predecessors = {node: None for node in graph}

    # Fila de prioridade para armazenar tuplas (distância, nó)
    # A fila automaticamente mantém o nó com a menor distância no topo
    priority_queue = [(0, start_node)]

    while priority_queue:
        # Extrai o nó com a menor distância da fila
        current_distance, current_node = heapq.heappop(priority_queue)

        # Se a distância atual for maior que a distância já encontrada,
        # significa que já encontramos um caminho mais curto para este nó,
        # então o ignoramos
        if current_distance > distances[current_node]:
            continue

        # Explora os vizinhos do nó atual
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            # Se encontrarmos um caminho mais curto para o vizinho
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances, predecessors

def get_path(predecessors, start_node, end_node):
    """
    Recupera o caminho mais curto de end_node para start_node
    usando o dicionário de predecessores.
    """
    path = []
    current = end_node
    while current is not None:
        path.insert(0, current)
        current = predecessors[current]
    
    # Se o caminho não começar com o nó de partida, significa que não há caminho
    if path[0] != start_node:
        return []
        
    return path

# --- Exemplo de uso ---
if __name__ == "__main__":
    # Grafo de exemplo
    """graph = {
        'A': {'B': 3, 'C': 2},
        'B': {'A': 3, 'C': 1, 'D': 5},
        'C': {'A': 2, 'B': 1, 'D': 3, 'E': 6},
        'D': {'B': 5, 'C': 3, 'E': 4},
        'E': {'C': 6, 'D': 4}
    } """

    # Teste 1: Caminho indireto mais curto
    graph = {
   'A': {'B': 10, 'C': 1},
   'B': {'D': 2},
   'C': {'D': 5},
   'D': {}
}

# Cenário:
# Mudar end_node = 'D'
# - Caminho direto A -> B -> D custa 12 (10 + 2)
# - Caminho indireto A -> C -> D custa 6 (1 + 5)
# O algoritmo deve escolher A -> C -> D

    start_node = 'A'
    distances, predecessors = dijkstra(graph, start_node)

    print("Distâncias a partir do nó inicial '{}':".format(start_node))
    for node, distance in sorted(distances.items()):
        print(f"  Para o nó '{node}': {distance}")

    print("\n--- Caminhos mais curtos ---")
    end_node = 'D'
    shortest_path = get_path(predecessors, start_node, end_node)
    
    if shortest_path:
        path_str = " -> ".join(shortest_path)
        print(f"Caminho mais curto de '{start_node}' para '{end_node}': {path_str}")
        print(f"Custo total: {distances[end_node]}")
    else:
        print(f"Não há caminho de '{start_node}' para '{end_node}'.")

    print("\n--- Teste com outro nó final ---")
    end_node = 'D'
    shortest_path = get_path(predecessors, start_node, end_node)
    
    if shortest_path:
        path_str = " -> ".join(shortest_path)
        print(f"Caminho mais curto de '{start_node}' para '{end_node}': {path_str}")
        print(f"Custo total: {distances[end_node]}")
    else:
        print(f"Não há caminho de '{start_node}' para '{end_node}'.")