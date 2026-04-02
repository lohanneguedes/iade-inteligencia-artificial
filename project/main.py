import osmnx as mapa               
import heapq                        
import matplotlib.pyplot as plt    
import math

V = 1.3  

def euclidiana(grafo_projetado, no_atual, no_destino):
    x1 = grafo_projetado.nodes[no_atual]['x']
    y1 = grafo_projetado.nodes[no_atual]['y']
    x2 = grafo_projetado.nodes[no_destino]['x']
    y2 = grafo_projetado.nodes[no_destino]['y']

    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2) 

def tempo_estimado(grafo):
    for origem, destino, chave, dados in grafo.edges(keys=True, data=True):
        comprimento = dados.get("length", 1.3)
        dados["tempo_viagem"] = comprimento / V

def estatisticas_percurso(grafo, caminho):
    if not caminho:
        return 0, 0.0, 0.0
    distancia_total = 0.0
    tempo_total = 0.0
    for i in range(len(caminho) - 1):
        no_atual, no_seguinte = caminho[i], caminho[i + 1]
        menor_comprimento = min(d.get("length", 0.0) for d in grafo[no_atual][no_seguinte].values())
        menor_tempo = min(d.get("tempo_viagem", 0.0) for d in grafo[no_atual][no_seguinte].values())
        distancia_total += menor_comprimento
        tempo_total += menor_tempo
    return len(caminho), distancia_total, tempo_total

def texto_distancia(metros):
    if metros < 1000:
        return f"{int(round(metros))} m"
    return f"{metros/1000:.2f} km"

def texto_tempo(segundos):
    if segundos < 3600:
        return f"{int(round(segundos/60))} min"
    horas = int(segundos // 3600)
    minutos = int(round((segundos % 3600) / 60))
    if minutos:
        return f"{horas} h {minutos} min"
    return f"{horas} h"

def rota_mais_curta(grafo, grafo_projetado, origem, destino):
    g_dist = {origem: 0.0}
    anterior = {origem: None}
    fila = [(0.0, origem)]
    nos_expandidos = 0

    while fila:
        f_atual, no_atual = heapq.heappop(fila)
        nos_expandidos += 1

        if no_atual == destino:
            rota = []
            while no_atual is not None:
                rota.append(no_atual)
                no_atual = anterior[no_atual]
            return rota[::-1], nos_expandidos

        for vizinho in grafo.neighbors(no_atual):
            melhor_len = min(
                (d.get("length") for d in grafo[no_atual][vizinho].values()
                 if d.get("length") is not None),
                default=None
            )
            if melhor_len is None:
                continue

            g_tentativo = g_dist[no_atual] + melhor_len
            if g_tentativo < g_dist.get(vizinho, float('inf')):
                g_dist[vizinho] = g_tentativo
                anterior[vizinho] = no_atual
                h = euclidiana(grafo_projetado, vizinho, destino)
                heapq.heappush(fila, (g_tentativo + h, vizinho))

    return None, nos_expandidos

mapa.settings.use_cache = True
mapa.settings.log_console = True

grafo = mapa.graph_from_place("Lisbon, Portugal", network_type="walk", simplify=True)
tempo_estimado(grafo)
grafo_projetado = mapa.project_graph(grafo)

ponto_inicio = (0, 0)
ponto_fim = (38.76013, -9.116786)

no_inicio = mapa.nearest_nodes(grafo, X=ponto_inicio[1], Y=ponto_inicio[0])
no_final = mapa.nearest_nodes(grafo, X=ponto_fim[1], Y=ponto_fim[0])

caminho, nos_expandidos = rota_mais_curta(grafo, grafo_projetado, no_inicio, no_final)

if caminho:
    n, dist, tempo = estatisticas_percurso(grafo, caminho)
    print(f"Nos expandidos: {nos_expandidos}")
    print(f"Nos no caminho: {n}")
    print(f"Distancia: {texto_distancia(dist)}")
    print(f"Tempo previsto: {texto_tempo(tempo)}")
    
    mapa.plot_graph_route(grafo, caminho, route_color="green", route_linewidth=4, node_size=0)
    plt.show()
else:
    caminho_alt = mapa.shortest_path(grafo, no_inicio, no_final, weight="length")
    if caminho_alt:
        n, dist, tempo = estatisticas_percurso(grafo, caminho_alt)
        print(f"Nos expandidos: {nos_expandidos}")
        print(f"Nos no caminho: {n}")
        print(f"Distancia: {texto_distancia(dist)}")
        print(f"Tempo previsto: {texto_tempo(tempo)}")
       
        mapa.plot_graph_route(grafo, caminho_alt, route_color="orange", route_linewidth=3, node_size=0)
        plt.show()
        caminho = caminho_alt
    else:
        print(f"Nos expandidos: {nos_expandidos}")
        print("Sem rota. Verifique os pontos e a área do grafo.")
