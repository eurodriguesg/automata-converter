"""
Conversor de AFND para AFD usando o algoritmo de construção de subconjuntos
"""

from afnd import AFND
from afd import AFD


class Conversor:
    def __init__(self, afnd):
        """
        Inicializa o conversor com um AFND
        
        Args:
            afnd: Instância de AFND a ser convertida
        """
        self.afnd = afnd
        self.mapeamento_estados = {}  # Mapeia conjuntos de estados para nomes de estados do AFD
        self.contador_estados = 0
    
    def _conjunto_para_nome(self, conjunto):
        """
        Converte um conjunto de estados em um nome de estado para o AFD
        
        Args:
            conjunto: Conjunto de estados do AFND
            
        Returns:
            Nome do estado no AFD (string)
        """
        # Usar tupla ordenada como chave para o dicionário
        chave = tuple(sorted(conjunto))
        
        if chave not in self.mapeamento_estados:
            # Criar um nome legível para o novo estado
            if len(conjunto) == 0:
                nome = "∅"
            elif len(conjunto) == 1:
                nome = list(conjunto)[0]
            else:
                nome = "{" + ",".join(sorted(conjunto)) + "}"
            
            self.mapeamento_estados[chave] = nome
        
        return self.mapeamento_estados[chave]
    
    def _nome_para_conjunto(self, nome):
        """
        Converte um nome de estado do AFD de volta para conjunto de estados do AFND
        
        Args:
            nome: Nome do estado no AFD
            
        Returns:
            Conjunto de estados do AFND
        """
        if nome == "∅":
            return set()
        
        # Encontrar a chave correspondente ao nome
        for chave, valor in self.mapeamento_estados.items():
            if valor == nome:
                return set(chave)
        
        return set()
    
    def converter(self, verbose=True):
        """
        Converte o AFND em AFD usando o algoritmo de construção de subconjuntos
        
        Args:
            verbose: Se True, imprime informações sobre o processo de conversão
            
        Returns:
            Instância de AFD
        """
        if verbose:
            print("\n" + "="*60)
            print("INICIANDO CONVERSÃO DE AFND PARA AFD")
            print("="*60)
        
        # Passo 1: Calcular o ε-fecho do estado inicial
        estado_inicial_fecho = self.afnd.epsilon_fecho(self.afnd.estado_inicial)
        estado_inicial_afd = self._conjunto_para_nome(estado_inicial_fecho)
        
        if verbose:
            print(f"\n1. Estado inicial do AFND: {self.afnd.estado_inicial}")
            print(f"   ε-fecho({self.afnd.estado_inicial}) = {sorted(estado_inicial_fecho)}")
            print(f"   Estado inicial do AFD: {estado_inicial_afd}")
        
        # Inicializar estruturas do AFD
        estados_afd = {estado_inicial_afd}
        transicoes_afd = {}
        estados_finais_afd = set()
        
        # Fila de estados a processar
        fila = [estado_inicial_afd]
        processados = set()
        
        if verbose:
            print(f"\n2. Processando estados:")
        
        passo = 1
        # Passo 2: Construir o AFD
        while fila:
            estado_atual_afd = fila.pop(0)
            
            if estado_atual_afd in processados:
                continue
            
            processados.add(estado_atual_afd)
            conjunto_atual = self._nome_para_conjunto(estado_atual_afd)
            
            if verbose:
                print(f"\n   Passo {passo}: Processando estado {estado_atual_afd}")
                print(f"   Conjunto: {sorted(conjunto_atual)}")
            
            # Verificar se é estado final (contém algum estado final do AFND)
            if conjunto_atual & self.afnd.estados_finais:
                estados_finais_afd.add(estado_atual_afd)
                if verbose:
                    print(f"   → É estado final (contém: {sorted(conjunto_atual & self.afnd.estados_finais)})")
            
            # Inicializar transições para este estado
            if estado_atual_afd not in transicoes_afd:
                transicoes_afd[estado_atual_afd] = {}
            
            # Para cada símbolo do alfabeto
            for simbolo in sorted(self.afnd.alfabeto):
                # Calcular mover(conjunto_atual, simbolo)
                movido = self.afnd.mover(conjunto_atual, simbolo)
                
                # Calcular ε-fecho(movido)
                fecho_movido = self.afnd.epsilon_fecho(movido)
                
                # Criar nome para o novo estado
                novo_estado_afd = self._conjunto_para_nome(fecho_movido)
                
                if verbose:
                    print(f"   Símbolo '{simbolo}':")
                    print(f"      mover({sorted(conjunto_atual)}, {simbolo}) = {sorted(movido)}")
                    print(f"      ε-fecho({sorted(movido)}) = {sorted(fecho_movido)}")
                    print(f"      → Novo estado: {novo_estado_afd}")
                
                # Adicionar transição
                transicoes_afd[estado_atual_afd][simbolo] = novo_estado_afd
                
                # Adicionar novo estado à fila se ainda não foi processado
                if novo_estado_afd not in processados and novo_estado_afd not in fila:
                    estados_afd.add(novo_estado_afd)
                    fila.append(novo_estado_afd)
            
            passo += 1
        
        if verbose:
            print(f"\n3. Conversão concluída!")
            print(f"   Total de estados no AFD: {len(estados_afd)}")
            print(f"   Estados finais: {sorted(estados_finais_afd, key=str)}")
        
        # Criar e retornar o AFD
        afd = AFD(
            estados=list(estados_afd),
            alfabeto=list(self.afnd.alfabeto),
            transicoes=transicoes_afd,
            estado_inicial=estado_inicial_afd,
            estados_finais=list(estados_finais_afd)
        )
        
        if verbose:
            print("\n" + "="*60)
        
        return afd
    
    @staticmethod
    def converter_afnd_para_afd(afnd, verbose=True):
        """
        Método estático para facilitar a conversão
        
        Args:
            afnd: Instância de AFND
            verbose: Se True, imprime informações sobre o processo
            
        Returns:
            Instância de AFD
        """
        conversor = Conversor(afnd)
        return conversor.converter(verbose=verbose)
