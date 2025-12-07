# 🎓 Apresentação - Conversor de Autômatos

## Projeto: Conversor de AFND para AFD

**Disciplina**: Teoria da Computação  
**Data**: Dezembro 2025  
**Status**: ✅ Completo e Funcional

---

## 📋 Objetivo do Projeto

Desenvolver um programa que realize a conversão de um **Autômato Finito Não Determinístico (AFND)** em um **Autômato Finito Determinístico (AFD)**.

---

## 🎯 Entregas Realizadas

### ✅ Implementação
- Classe `AFND` completa
- Classe `AFD` completa
- Algoritmo de construção de subconjuntos
- Função de ε-fecho (epsilon closure)
- Função MOVER

### ✅ Interface
- Modo linha de comando
- Modo interativo
- Leitura de arquivos JSON
- Salvamento de resultados
- Teste de cadeias

### ✅ Exemplos
- 3 exemplos funcionais de AFNDs
- Casos com e sem transições épsilon
- Diferentes tipos de linguagens

### ✅ Testes
- Suite completa de testes unitários
- 6 testes implementados
- 100% de taxa de sucesso

### ✅ Documentação
- README com visão geral
- Guia de instalação
- Fundamentação teórica
- Documentação dos exemplos

---

## 🔬 Fundamentação Teórica

### AFND (Autômato Finito Não Determinístico)
- Múltiplas transições possíveis para um mesmo símbolo
- Pode ter transições épsilon (ε)
- Mais intuitivo para modelar algumas linguagens

### AFD (Autômato Finito Determinístico)
- Exatamente uma transição por símbolo
- Não possui transições épsilon
- Mais eficiente para processar entrada

### Algoritmo Implementado
**Construção de Subconjuntos** (Subset Construction)
- Cada estado do AFD = conjunto de estados do AFND
- Garante equivalência de linguagens
- Complexidade: O(2^n) no pior caso

---

## 💻 Demonstração Prática

### Exemplo 1: Linguagem L = {w | w termina com "ab"}

#### AFND Original
```
Estados: {q0, q1, q2}
Alfabeto: {a, b}
Estado inicial: q0
Estados finais: {q2}

Transições:
  δ(q0, a) = {q0, q1}  ← não determinístico!
  δ(q0, b) = {q0}
  δ(q1, b) = {q2}
```

#### AFD Resultante
```
Estados: {q0, {q0,q1}, {q0,q2}}
Estado inicial: q0
Estados finais: {{q0,q2}}

Transições:
  δ(q0, a) = {q0,q1}     ← determinístico!
  δ(q0, b) = q0
  δ({q0,q1}, a) = {q0,q1}
  δ({q0,q1}, b) = {q0,q2}
  δ({q0,q2}, a) = {q0,q1}
  δ({q0,q2}, b) = q0
```

#### Testes de Cadeias
- "ab" → ✅ ACEITA
- "aab" → ✅ ACEITA
- "bab" → ✅ ACEITA
- "a" → ❌ REJEITA
- "ba" → ❌ REJEITA

---

## 📊 Resultados dos Testes

```
╔════════════════════════════════════════════════════════════╗
║            SUITE DE TESTES - CONVERSOR DE AUTÔMATOS       ║
╚════════════════════════════════════════════════════════════╝

✅ Teste 1: ε-fecho
✅ Teste 2: Função MOVER
✅ Teste 3: Conversão Simples
✅ Teste 4: Conversão com ε-transições
✅ Teste 5: Arquivos de Exemplo
✅ Teste 6: Verificação de Determinismo

Testes executados: 6
Testes aprovados: 6
Testes reprovados: 0
Taxa de sucesso: 100.0%

🎉 TODOS OS TESTES PASSARAM! 🎉
```

---

## 🏗️ Arquitetura do Projeto

```
┌─────────────────────────────────────────────────┐
│                   main.py                       │
│         (Interface do Usuário)                  │
└──────────────┬──────────────────────────────────┘
               │
       ┌───────┴───────┐
       │               │
       ▼               ▼
┌─────────────┐  ┌─────────────┐
│   afnd.py   │  │   afd.py    │
│   (Classe   │  │   (Classe   │
│    AFND)    │  │    AFD)     │
└──────┬──────┘  └──────▲──────┘
       │                │
       │     ┌──────────┘
       │     │
       ▼     │
   ┌─────────────────┐
   │  conversor.py   │
   │   (Algoritmo)   │
   └─────────────────┘
```

---

## 🎨 Características Técnicas

### Linguagem
- **Python 3.7+**
- Nenhuma dependência externa
- Apenas biblioteca padrão

### Funcionalidades
✅ Conversão AFND → AFD  
✅ Suporte a transições ε  
✅ Processamento de cadeias  
✅ Visualização de transições  
✅ Modo verbose (passo a passo)  
✅ Salvamento em JSON  

### Qualidade
✅ Código limpo e documentado  
✅ Tratamento de erros  
✅ Testes automatizados  
✅ Documentação completa  
✅ Exemplos funcionais  

---

## 📚 Estrutura de Arquivos

```
automata-converter/
├── main.py                 # Programa principal
├── afnd.py                 # Classe AFND
├── afd.py                  # Classe AFD
├── conversor.py            # Algoritmo
├── test_conversor.py       # Testes
├── README.md               # Visão geral
├── INSTALACAO.md           # Guia de uso
├── TEORIA.md               # Teoria completa
├── GUIA_RAPIDO.md          # Início rápido
├── RESUMO_PROJETO.md       # Status
└── exemplos/
    ├── exemplo1.json       # Termina com "ab"
    ├── exemplo2.json       # Com transições ε
    └── exemplo3.json       # Contém "000"
```

---

## 🚀 Como Executar

### Opção 1: Arquivo específico
```powershell
python main.py exemplos/exemplo1.json
```

### Opção 2: Modo interativo
```powershell
python main.py
```

### Opção 3: Executar testes
```powershell
python test_conversor.py
```

---

## 💡 Diferenciais do Projeto

1. **Completo**: Implementa totalmente o algoritmo teórico
2. **Robusto**: Trata transições épsilon e casos especiais
3. **Testado**: Suite de testes com 100% de sucesso
4. **Documentado**: Teoria + prática bem explicadas
5. **Didático**: Modo verbose mostra o processo passo a passo
6. **Prático**: Interface simples e exemplos funcionais

---

## 🎓 Conceitos Aplicados

### Teoria da Computação
- Autômatos Finitos
- Linguagens Regulares
- Equivalência AFND ↔ AFD
- Construção de Subconjuntos
- ε-fecho (Epsilon Closure)

### Programação
- Orientação a Objetos
- Estruturas de Dados (conjuntos, dicionários)
- Algoritmos de grafos (DFS para ε-fecho)
- Testes unitários
- Documentação técnica

---

## 📈 Complexidade

### Tempo
- ε-fecho: O(|Q| × |transições ε|)
- Conversão: O(2^|Q| × |Σ|)
- Processamento: O(|w|) no AFD

### Espaço
- AFND: O(|Q| + |δ|)
- AFD: O(2^|Q|) no pior caso
- Na prática: muito menor!

---

## 🏆 Resultados

### Quantitativos
- **Linhas de código**: ~600 (bem comentado)
- **Testes**: 6 suites, 100% sucesso
- **Exemplos**: 3 casos diferentes
- **Documentação**: 5 arquivos completos

### Qualitativos
- ✅ Funcionamento correto
- ✅ Código limpo
- ✅ Fácil de usar
- ✅ Bem documentado
- ✅ Extensível

---

## 🎯 Conclusão

O projeto **Conversor de Autômatos** atende completamente aos requisitos propostos:

✅ Implementa conversão de AFND para AFD  
✅ Utiliza algoritmo correto (construção de subconjuntos)  
✅ Suporta transições épsilon  
✅ Testado e verificado  
✅ Documentado e pronto para uso  

**Status Final**: ✅ COMPLETO E FUNCIONAL

---

## 📚 Referências

1. Hopcroft, Motwani, Ullman - "Introduction to Automata Theory"
2. Sipser - "Introduction to the Theory of Computation"
3. Linz - "An Introduction to Formal Languages and Automata"

---

## 🙋 Perguntas?

**Documentação completa em**:
- README.md
- INSTALACAO.md
- TEORIA.md
- GUIA_RAPIDO.md

**Executar demonstração**:
```powershell
python main.py exemplos/exemplo1.json
```

---

## 🎉 Obrigado!

**Projeto pronto para apresentação e entrega!**

---

*Desenvolvido como projeto acadêmico de Teoria da Computação*  
*Dezembro 2025*
