"""
Classe para representar um Autômato Finito Não Determinístico (AFND)
"""

class AFND:
    def __init__(self, estados, alfabeto, transicoes, estado_inicial, estados_finais):
        """
        Inicializa um AFND
        
        Args:
            estados: Lista de estados do autômato
            alfabeto: Lista de símbolos do alfabeto (sem incluir épsilon)
            transicoes: Dicionário de transições {estado: {símbolo: [estados_destino]}}
            estado_inicial: Estado inicial do autômato
            estados_finais: Lista de estados finais/de aceitação
        """
        self.estados = set(estados)
        self.alfabeto = set(alfabeto)
        self.transicoes = transicoes
        self.estado_inicial = estado_inicial
        self.estados_finais = set(estados_finais)
        
        # Verificar se há transições épsilon
        self.tem_epsilon = self._verificar_epsilon()
    
    def _verificar_epsilon(self):
        """Verifica se o AFND possui transições épsilon"""
        for estado in self.transicoes:
            if 'ε' in self.transicoes[estado] or 'epsilon' in self.transicoes[estado]:
                return True
        return False
    
    def epsilon_fecho(self, estados):
        """
        Calcula o ε-fecho de um conjunto de estados
        
        Args:
            estados: Conjunto de estados ou estado único
            
        Returns:
            Conjunto de estados alcançáveis por transições épsilon
        """
        # Converter para conjunto se for um único estado
        if isinstance(estados, str):
            estados = {estados}
        elif isinstance(estados, list):
            estados = set(estados)
        
        fecho = set(estados)
        pilha = list(estados)
        
        while pilha:
            estado_atual = pilha.pop()
            
            # Verificar transições épsilon (suporta 'ε' e 'epsilon')
            if estado_atual in self.transicoes:
                trans_epsilon = []
                if 'ε' in self.transicoes[estado_atual]:
                    trans_epsilon = self.transicoes[estado_atual]['ε']
                elif 'epsilon' in self.transicoes[estado_atual]:
                    trans_epsilon = self.transicoes[estado_atual]['epsilon']
                
                for proximo_estado in trans_epsilon:
                    if proximo_estado not in fecho:
                        fecho.add(proximo_estado)
                        pilha.append(proximo_estado)
        
        return fecho
    
    def mover(self, estados, simbolo):
        """
        Calcula os estados alcançáveis a partir de um conjunto de estados
        através de um símbolo específico (sem considerar épsilon)
        
        Args:
            estados: Conjunto de estados
            simbolo: Símbolo do alfabeto
            
        Returns:
            Conjunto de estados alcançáveis
        """
        resultado = set()
        
        for estado in estados:
            if estado in self.transicoes and simbolo in self.transicoes[estado]:
                resultado.update(self.transicoes[estado][simbolo])
        
        return resultado
    
    def __str__(self):
        """Representação em string do AFND"""
        resultado = "=== AFND ===\n"
        resultado += f"Estados: {sorted(self.estados)}\n"
        resultado += f"Alfabeto: {sorted(self.alfabeto)}\n"
        resultado += f"Estado inicial: {self.estado_inicial}\n"
        resultado += f"Estados finais: {sorted(self.estados_finais)}\n"
        resultado += f"Possui transições épsilon: {'Sim' if self.tem_epsilon else 'Não'}\n"
        resultado += "\nTransições:\n"
        
        for estado in sorted(self.transicoes.keys()):
            for simbolo in sorted(self.transicoes[estado].keys()):
                destinos = self.transicoes[estado][simbolo]
                for destino in sorted(destinos):
                    resultado += f"  δ({estado}, {simbolo}) = {destino}\n"
        
        return resultado
    
    @staticmethod
    def from_json(data):
        """
        Cria um AFND a partir de dados em formato de dicionário (JSON)
        
        Args:
            data: Dicionário com as chaves: estados, alfabeto, transicoes, 
                  estado_inicial, estados_finais
                  
        Returns:
            Instância de AFND
        """
        return AFND(
            estados=data['estados'],
            alfabeto=data['alfabeto'],
            transicoes=data['transicoes'],
            estado_inicial=data['estado_inicial'],
            estados_finais=data['estados_finais']
        )
