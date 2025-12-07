# Teoria: Conversão de AFND para AFD

## 📚 Fundamentos Teóricos

### Definição Formal de AFND

Um **Autômato Finito Não Determinístico (AFND)** é uma 5-tupla:

**M = (Q, Σ, δ, q₀, F)** onde:

- **Q**: Conjunto finito de estados
- **Σ**: Alfabeto de entrada
- **δ**: Q × (Σ ∪ {ε}) → P(Q) - Função de transição
  - P(Q) é o conjunto potência de Q (conjunto de todos os subconjuntos)
- **q₀**: Estado inicial (q₀ ∈ Q)
- **F**: Conjunto de estados finais (F ⊆ Q)

### Definição Formal de AFD

Um **Autômato Finito Determinístico (AFD)** é uma 5-tupla:

**M' = (Q', Σ, δ', q'₀, F')** onde:

- **Q'**: Conjunto finito de estados
- **Σ**: Alfabeto de entrada (mesmo do AFND)
- **δ'**: Q' × Σ → Q' - Função de transição determinística
  - Para cada estado e símbolo, há exatamente um estado destino
- **q'₀**: Estado inicial
- **F'**: Conjunto de estados finais

## 🔄 Algoritmo de Construção de Subconjuntos

### Teorema da Equivalência

**Teorema**: Para todo AFND existe um AFD equivalente que reconhece a mesma linguagem.

### Ideia Principal

Cada estado do AFD corresponde a um **conjunto de estados** do AFND. Se o AFND pode estar em múltiplos estados simultaneamente, o AFD estará em um único estado que representa esse conjunto.

### Funções Auxiliares

#### 1. ε-fecho (Epsilon Closure)

**Definição**: ε-fecho(q) é o conjunto de estados alcançáveis a partir de q usando apenas transições ε.

**Algoritmo**:
```
ε-fecho(q):
    pilha := {q}
    resultado := {q}
    
    enquanto pilha não está vazia:
        r := pilha.pop()
        
        para cada s em δ(r, ε):
            se s não está em resultado:
                resultado.add(s)
                pilha.push(s)
    
    retornar resultado
```

**Exemplo**:
```
Se temos: q0 --ε--> q1 --ε--> q2
Então: ε-fecho(q0) = {q0, q1, q2}
```

#### 2. MOVER

**Definição**: MOVER(T, a) é o conjunto de estados alcançáveis a partir de qualquer estado em T usando o símbolo a (sem considerar ε).

**Fórmula**:
```
MOVER(T, a) = ⋃ δ(q, a) para todo q ∈ T
```

### Algoritmo Principal

```
Converter-AFND-para-AFD(M):
    // M = (Q, Σ, δ, q₀, F)
    
    // 1. Estado inicial do AFD
    q'₀ := ε-fecho(q₀)
    Q' := {q'₀}
    δ' := {}
    F' := {}
    fila := [q'₀]
    processados := {}
    
    // 2. Processar cada estado
    enquanto fila não está vazia:
        T := fila.dequeue()
        processados.add(T)
        
        // 3. Para cada símbolo do alfabeto
        para cada a ∈ Σ:
            // 4. Calcular novo estado
            U := ε-fecho(MOVER(T, a))
            
            // 5. Adicionar transição
            δ'(T, a) := U
            
            // 6. Adicionar novo estado se necessário
            se U não está em processados e U não está em fila:
                Q'.add(U)
                fila.enqueue(U)
        
        // 7. Verificar se é estado final
        se T ∩ F ≠ ∅:
            F'.add(T)
    
    retornar M' = (Q', Σ, δ', q'₀, F')
```

## 📊 Exemplo Passo a Passo

### AFND de Entrada

**Linguagem**: Cadeias sobre {a, b} que terminam com "ab"

```
Estados: Q = {q0, q1, q2}
Alfabeto: Σ = {a, b}
Estado inicial: q₀ = q0
Estados finais: F = {q2}

Transições:
    δ(q0, a) = {q0, q1}
    δ(q0, b) = {q0}
    δ(q1, b) = {q2}
```

### Conversão Detalhada

#### Passo 1: Estado Inicial
```
q'₀ = ε-fecho(q0) = {q0}
(não há transições ε)
```

#### Passo 2: Processar {q0}

**Para símbolo 'a':**
```
MOVER({q0}, a) = {q0, q1}
ε-fecho({q0, q1}) = {q0, q1}
δ'({q0}, a) = {q0, q1}
```

**Para símbolo 'b':**
```
MOVER({q0}, b) = {q0}
ε-fecho({q0}) = {q0}
δ'({q0}, b) = {q0}
```

#### Passo 3: Processar {q0, q1}

**Para símbolo 'a':**
```
MOVER({q0, q1}, a) = δ(q0, a) ∪ δ(q1, a)
                   = {q0, q1} ∪ ∅
                   = {q0, q1}
δ'({q0, q1}, a) = {q0, q1}
```

**Para símbolo 'b':**
```
MOVER({q0, q1}, b) = δ(q0, b) ∪ δ(q1, b)
                   = {q0} ∪ {q2}
                   = {q0, q2}
δ'({q0, q1}, b) = {q0, q2}
```

#### Passo 4: Processar {q0, q2}

**Para símbolo 'a':**
```
MOVER({q0, q2}, a) = {q0, q1}
δ'({q0, q2}, a) = {q0, q1}
```

**Para símbolo 'b':**
```
MOVER({q0, q2}, b) = {q0}
δ'({q0, q2}, b) = {q0}
```

#### Passo 5: Estados Finais

Estados finais do AFD são aqueles que contêm q2:
```
F' = {{q0, q2}}
```

### AFD Resultante

```
Estados: Q' = {{q0}, {q0, q1}, {q0, q2}}
Alfabeto: Σ = {a, b}
Estado inicial: q'₀ = {q0}
Estados finais: F' = {{q0, q2}}

Transições:
    δ'({q0}, a) = {q0, q1}
    δ'({q0}, b) = {q0}
    δ'({q0, q1}, a) = {q0, q1}
    δ'({q0, q1}, b) = {q0, q2}
    δ'({q0, q2}, a) = {q0, q1}
    δ'({q0, q2}, b) = {q0}
```

## 📈 Complexidade

### Número de Estados

- **AFND**: n estados
- **AFD**: No pior caso, 2ⁿ estados
  - Por quê? Cada subconjunto de Q é um possível estado
  - Na prática, geralmente bem menor

### Exemplos:

| AFND (estados) | AFD (pior caso) | AFD (típico) |
|----------------|-----------------|--------------|
| 3              | 2³ = 8          | 3-4          |
| 4              | 2⁴ = 16         | 5-8          |
| 5              | 2⁵ = 32         | 8-15         |
| 10             | 2¹⁰ = 1024      | 20-100       |

### Complexidade Temporal

- **Construção**: O(2ⁿ × |Σ|)
  - 2ⁿ: possíveis estados do AFD
  - |Σ|: tamanho do alfabeto

- **Reconhecimento de cadeia**:
  - AFND: O(|Q|² × |w|) onde w é a cadeia
  - AFD: O(|w|) - muito mais eficiente!

## 🎓 Propriedades Importantes

### 1. Equivalência de Linguagens

**Teorema**: O AFD resultante reconhece exatamente a mesma linguagem que o AFND original.

**Prova**: Por construção, o AFD simula todas as computações possíveis do AFND.

### 2. Transições Épsilon

**Como lidar**:
- Sempre aplicar ε-fecho após MOVER
- ε-fecho do estado inicial é crucial
- Garante que transições "invisíveis" sejam consideradas

### 3. Determinismo

**AFD garante**:
- Para cada (estado, símbolo), exatamente 1 transição
- Processamento eficiente de cadeias
- Implementação mais simples

## 🔍 Casos Especiais

### 1. AFND sem transições ε

Se não há transições ε:
```
ε-fecho(q) = {q} para todo q
```

### 2. Estado vazio (∅)

Se MOVER(T, a) = ∅:
```
ε-fecho(∅) = ∅
```
Estado ∅ é estado de rejeição (não final).

### 3. Minimização

O AFD resultante pode não ser mínimo. Para minimizar:
1. Converter AFND → AFD (algoritmo apresentado)
2. Aplicar algoritmo de minimização de AFD

## 📚 Referências Bibliográficas

1. **Hopcroft, Motwani, Ullman** - "Introduction to Automata Theory, Languages, and Computation" (3ª ed)
   - Capítulo 2: Autômatos Finitos

2. **Sipser** - "Introduction to the Theory of Computation" (3ª ed)
   - Capítulo 1: Linguagens Regulares

3. **Linz** - "An Introduction to Formal Languages and Automata" (6ª ed)
   - Capítulo 2: Autômatos Finitos

## 💡 Exercícios Propostos

1. Converta manualmente o exemplo2.json (com ε) para AFD
2. Crie um AFND para L = {w | w contém "aa" ou "bb"}
3. Demonstre que todo AFD é também um AFND
4. Calcule o número exato de estados do AFD para exemplo3.json

## 🎯 Aplicações Práticas

### 1. Análise Léxica (Compiladores)
- Reconhecimento de tokens
- Identificadores, números, palavras-chave

### 2. Processamento de Texto
- Busca de padrões
- Validação de entrada

### 3. Protocolos de Rede
- Validação de pacotes
- Máquinas de estado de protocolos

### 4. Sistemas Embarcados
- Controle de processos
- Sistemas de tempo real
