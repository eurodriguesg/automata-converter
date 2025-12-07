"""
Classe para representar um Autômato Finito Determinístico (AFD)
"""

class AFD:
    def __init__(self, estados, alfabeto, transicoes, estado_inicial, estados_finais):
        """
        Inicializa um AFD
        
        Args:
            estados: Lista de estados do autômato
            alfabeto: Lista de símbolos do alfabeto
            transicoes: Dicionário de transições {estado: {símbolo: estado_destino}}
            estado_inicial: Estado inicial do autômato
            estados_finais: Lista de estados finais/de aceitação
        """
        self.estados = set(estados)
        self.alfabeto = set(alfabeto)
        self.transicoes = transicoes
        self.estado_inicial = estado_inicial
        self.estados_finais = set(estados_finais)
    
    def processar_cadeia(self, cadeia):
        """
        Processa uma cadeia de entrada e verifica se é aceita pelo AFD
        
        Args:
            cadeia: String a ser processada
            
        Returns:
            Tupla (aceita, caminho) onde:
                - aceita: True se a cadeia é aceita, False caso contrário
                - caminho: Lista de estados visitados durante o processamento
        """
        estado_atual = self.estado_inicial
        caminho = [estado_atual]
        
        for simbolo in cadeia:
            if simbolo not in self.alfabeto:
                return False, caminho
            
            if estado_atual not in self.transicoes or simbolo not in self.transicoes[estado_atual]:
                return False, caminho
            
            estado_atual = self.transicoes[estado_atual][simbolo]
            caminho.append(estado_atual)
        
        aceita = estado_atual in self.estados_finais
        return aceita, caminho
    
    def __str__(self):
        """Representação em string do AFD"""
        resultado = "=== AFD ===\n"
        resultado += f"Estados: {sorted(self.estados, key=str)}\n"
        resultado += f"Alfabeto: {sorted(self.alfabeto)}\n"
        resultado += f"Estado inicial: {self.estado_inicial}\n"
        resultado += f"Estados finais: {sorted(self.estados_finais, key=str)}\n"
        resultado += "\nTransições:\n"
        
        # Ordenar estados para exibição consistente
        estados_ordenados = sorted(self.transicoes.keys(), key=str)
        
        for estado in estados_ordenados:
            for simbolo in sorted(self.transicoes[estado].keys()):
                destino = self.transicoes[estado][simbolo]
                resultado += f"  δ({estado}, {simbolo}) = {destino}\n"
        
        return resultado
    
    def to_json(self):
        """
        Converte o AFD para formato de dicionário (JSON)
        
        Returns:
            Dicionário com a estrutura do AFD
        """
        return {
            'estados': sorted(list(self.estados), key=str),
            'alfabeto': sorted(list(self.alfabeto)),
            'transicoes': self.transicoes,
            'estado_inicial': self.estado_inicial,
            'estados_finais': sorted(list(self.estados_finais), key=str)
        }
    
    def exibir_tabela_transicao(self):
        """Exibe a tabela de transição do AFD de forma formatada"""
        print("\n=== Tabela de Transição do AFD ===")
        
        # Cabeçalho
        alfabeto_ordenado = sorted(self.alfabeto)
        header = "Estado".ljust(20) + " | " + " | ".join([s.ljust(15) for s in alfabeto_ordenado])
        print(header)
        print("-" * len(header))
        
        # Linhas da tabela
        estados_ordenados = sorted(self.estados, key=str)
        for estado in estados_ordenados:
            # Marcar estado inicial e finais
            estado_str = str(estado)
            if estado == self.estado_inicial:
                estado_str = "→ " + estado_str
            if estado in self.estados_finais:
                estado_str = "* " + estado_str
            
            linha = estado_str.ljust(20) + " | "
            
            transicoes_linha = []
            for simbolo in alfabeto_ordenado:
                if estado in self.transicoes and simbolo in self.transicoes[estado]:
                    destino = str(self.transicoes[estado][simbolo])
                else:
                    destino = "-"
                transicoes_linha.append(destino.ljust(15))
            
            linha += " | ".join(transicoes_linha)
            print(linha)
        
        print("\nLegenda: → estado inicial | * estado final")
