class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo


class Pilha:
    def __init__(self):
        self.topo = None

    def esta_vazia(self):
        return self.topo is None

    def empilhar(self, valor):
        self.topo = No(valor, self.topo)

    def desempilhar(self):
        if self.esta_vazia():
            raise IndexError("Pilha vazia")
        valor = self.topo.valor
        self.topo = self.topo.proximo
        return valor


class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def esta_vazia(self):
        return self.inicio is None

    def enfileirar(self, valor):
        novo = No(valor)
        if self.esta_vazia():
            self.inicio = novo
        else:
            self.fim.proximo = novo
        self.fim = novo

    def desenfileirar(self):
        if self.esta_vazia():
            raise IndexError("Fila vazia")
        valor = self.inicio.valor
        self.inicio = self.inicio.proximo
        if self.inicio is None:
            self.fim = None
        return valor


class Grafo:
    def __init__(self):
        self._adj = {}

    def tem_vertice(self, vertice):
        return vertice in self._adj

    def adicionar_vertice(self, vertice):
        if self.tem_vertice(vertice):
            return False
        self._adj[vertice] = []
        return True

    def adicionar_aresta(self, a, b):
        if not self.tem_vertice(a) or not self.tem_vertice(b):
            return False
        if a == b or b in self._adj[a]:
            return False
        self._adj[a].append(b)
        self._adj[b].append(a)
        return True

    def remover_aresta(self, a, b):
        if not self.tem_vertice(a) or not self.tem_vertice(b):
            return False
        if b not in self._adj[a]:
            return False
        self._adj[a].remove(b)
        self._adj[b].remove(a)
        return True

    def vizinhos(self, vertice):
        return list(self._adj[vertice])

    def vertices(self):
        return list(self._adj)


def criar_rede(classe_rede):
    grafo = Grafo()
    equipes = [
        "Suporte", "Infraestrutura", "Desenvolvimento", "Design",
        "Marketing", "Vendas", "Diretoria", "Financeiro", "RH",
        "Juridico", "Ouvidoria",
    ]
    for equipe in equipes:
        grafo.adicionar_vertice(equipe)

    contatos = [
        ("Suporte", "Infraestrutura"),
        ("Suporte", "Desenvolvimento"),
        ("Infraestrutura", "Desenvolvimento"),
        ("Infraestrutura", "Financeiro"),
        ("Financeiro", "Juridico"),
        ("Financeiro", "RH"),
        ("RH", "Diretoria"),
        ("Desenvolvimento", "Design"),
        ("Design", "Marketing"),
        ("Marketing", "Juridico"),
        ("Marketing", "Vendas"),
        ("Vendas", "Diretoria"),
    ]
    for a, b in contatos:
        grafo.adicionar_aresta(a, b)

    return classe_rede(grafo)




def bfs(rede, origem):
    if not rede.grafo.tem_vertice(origem) or not rede.esta_disponivel(origem):
        return {}
    fila = Fila()
    fila.enfileirar(origem)
    anterior = {origem: None}
    while not fila.esta_vazia():
        atual = fila.desenfileirar()
        for vizinho in rede.vizinhos_disponiveis(atual):
            if vizinho not in anterior:
                anterior[vizinho] = atual
                fila.enfileirar(vizinho)
    return anterior


def menor_rota(rede, origem, destino):
    anterior = bfs(rede, origem)
    if destino not in anterior:
        return None

    rota = []
    atual = destino
    while atual is not None:
        rota.append(atual)
        atual = anterior[atual]
    rota.reverse()
    return rota

def dfs(rede, origem):
    if not rede.grafo.tem_vertice(origem) or not rede.esta_disponivel(origem):
        return []
    pilha = Pilha()
    pilha.empilhar(origem)
    visitados = {}
    ordem = []
    while not pilha.esta_vazia():
        atual = pilha.desempilhar()
        if atual not in visitados:
            visitados[atual] = True
            ordem.append(atual)
            for vizinho in rede.vizinhos_disponiveis(atual):
                if vizinho not in visitados:
                    pilha.empilhar(vizinho)
    return ordem
