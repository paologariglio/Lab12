import networkx as nx

from database.dao import DAO


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        self.G.clear()
        rotte = DAO.get_rotte(year)
        for r in rotte:
            if r.tipo_strada == "autostrada":
                fattore_strada = 1
            elif r.tipo_strada == "statale":
                fattore_strada = 1.5
            else:
                fattore_strada = 2

            peso = float(r.distanza) * fattore_strada
            r1 = r.id_magazzino1
            r2 = r.id_magazzino2
            self.G.add_edge(r1, r2, weight=peso)

    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        if self.G.number_of_edges() == 0:
            return None, None

        pesi = []
        for u,v,data in self.G.edges(data=True):
            pesi.append(data["weight"])

        return min(pesi), max(pesi)


    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        minori = 0
        maggiori = 0
        for u,v,data in self.G.edges(data=True):
            if data["weight"] < soglia:
                minori += 1
            if data["weight"] > soglia:
                maggiori += 1
        return minori, maggiori

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    def cammino_minimo_nx(self,soglia):
        G_temporaneo = nx.Graph()
        for u,v,data in self.G.edges(data=True):
            if data["weight"] > soglia:
                self.G_temporaneo.add_edge(u,v, weight=data["weight"])

        cammino_migliore = []
        peso_minimo = float("inf")

        for source, (distanze, percorsi) in nx.all_pairs_dijkstra(self.G_temporaneo, weight="weight"):
            for target, percorso in percorsi.items():
                if len(percorso) >= 3:
                    peso_totale = distanze[target]
                    if peso_totale < peso_minimo:
                        peso_minimo = peso_totale
                        cammino_migliore = percorso

        return cammino_migliore


    def cammino_minimo_ricorsione(self,soglia):
        self.cammino_migliore = []
        self.peso_minimo = float("inf")

        for nodo_partenza in self.G.nodes():
            self._ricorsione([nodo_partenza], 0, soglia)

        return self.cammino_migliore

    def _ricorsione(self, parziale, peso_attuale, soglia):
        if peso_attuale >= self.peso_minimo:
            return #esci dal ciclo perchè non ci serve

        if len(parziale) >= 3: #almeno 3 nodi
            self.peso_minimo = peso_attuale
            self.cammino_migliore = list(parziale)
            return

        ultimo_nodo = parziale[-1]
        for vicino in self.G.neighbors(ultimo_nodo):
            if vicino not in parziale: #per non tornare in un magazzino già visitato
                peso_arco = self.G[ultimo_nodo][vicino]["weight"]
                if peso_arco > soglia:
                    parziale.append(vicino)
                    self._ricorsione(parziale, peso_attuale+peso_arco, soglia)
                    parziale.pop()

