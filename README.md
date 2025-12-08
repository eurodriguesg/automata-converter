# Conversor de Autômatos - AFND para AFD

Este projeto implementa um conversor de **Autômato Finito Não Determinístico (AFND)** para **Autômato Finito Determinístico (AFD)** utilizando o algoritmo de construção de subconjuntos.

## 📋 Descrição

O programa recebe como entrada um AFND definido em formato JSON e realiza a conversão para um AFD equivalente, aplicando o algoritmo de construção de subconjuntos (subset construction).

### Características
- Suporte a transições épsilon (ε-transições)
- Cálculo automático de ε-fecho
- Geração de AFD minimizado
- Entrada e saída em formato JSON
- Visualização detalhada das transições

## 🚀 Como Usar

### Pré-requisitos
- Python 3.7 ou superior
- Navegador web moderno (para interface web)

### Instalação
```bash
# Clone o repositório
git clone https://github.com/eurodriguesg/automata-converter.git
cd automata-converter

# Não há dependências externas necessárias
```

### 🌐 Opção 1: Interface Web (Recomendado!)

```bash
# Iniciar servidor web
python server.py

# Abrir navegador em: http://localhost:8000
```

**Características da Interface Web:**
- ✨ Interface moderna e intuitiva
- 📂 Carregar exemplos com um clique
- 🔄 Conversão visual com feedback
- 📊 Tabela de transições formatada
- 🧪 Testar cadeias interativamente
- 💾 Salvar AFD em JSON
- 📱 Design responsivo

> 📖 **Guia completo**: Veja [WEB_GUIDE.md](WEB_GUIDE.md) para detalhes

### 💻 Opção 2: Linha de Comando

```bash
# Com arquivo específico
python main.py exemplos/exemplo1.json

# Modo interativo
python main.py
```

## 📝 Formato de Entrada

O AFND deve ser definido em um arquivo JSON com a seguinte estrutura:

```json
{
  "estados": ["q0", "q1", "q2"],
  "alfabeto": ["a", "b"],
  "estado_inicial": "q0",
  "estados_finais": ["q2"],
  "transicoes": {
    "q0": {
      "a": ["q0", "q1"],
      "b": ["q0"]
    },
    "q1": {
      "b": ["q2"]
    },
    "q2": {}
  }
}
```

### Com transições épsilon:

```json
{
  "estados": ["q0", "q1", "q2"],
  "alfabeto": ["a", "b"],
  "estado_inicial": "q0",
  "estados_finais": ["q2"],
  "transicoes": {
    "q0": {
      "ε": ["q1"],
      "a": ["q0"]
    },
    "q1": {
      "b": ["q2"]
    },
    "q2": {}
  }
}
```

## 📂 Estrutura do Projeto

```
automata-converter/
│
├── main.py                 # Programa principal
├── afnd.py                 # Classe AFND
├── afd.py                  # Classe AFD
├── conversor.py            # Algoritmo de conversão
├── test_conversor.py       # Testes unitários
│
├── README.md               # Este arquivo
├── INSTALACAO.md           # Guia de instalação detalhado
├── TEORIA.md               # Fundamentação teórica
├── requirements.txt        # Dependências (nenhuma externa)
├── .gitignore              # Arquivos ignorados pelo Git
│
└── exemplos/               # Exemplos de AFNDs
    ├── exemplo1.json       # AFND: termina com "ab"
    ├── exemplo2.json       # AFND: com transições ε
    ├── exemplo3.json       # AFND: contém "000"
    └── README.md           # Documentação dos exemplos
```

## 🔧 Algoritmo de Conversão

O conversor utiliza o **algoritmo de construção de subconjuntos**:

1. **Inicialização**: Calcula o ε-fecho do estado inicial
2. **Construção**: Para cada novo conjunto de estados:
   - Para cada símbolo do alfabeto
   - Calcula os estados alcançáveis
   - Calcula o ε-fecho dos estados alcançáveis
   - Adiciona o novo conjunto se ainda não existe
3. **Finalização**: Marca como finais os conjuntos que contêm estados finais do AFND

## 📊 Exemplos

Veja a pasta `exemplos/` para casos de teste prontos.

### Executar Testes

Para verificar se tudo está funcionando corretamente:

```bash
python test_conversor.py
```

## 📖 Documentação Adicional

- **[INSTALACAO.md](INSTALACAO.md)**: Guia completo de instalação e uso
- **[TEORIA.md](TEORIA.md)**: Fundamentação teórica e explicação do algoritmo
- **[exemplos/README.md](exemplos/README.md)**: Descrição detalhada dos exemplos

## 👤 Autor

Desenvolvido como projeto acadêmico de Teoria da Computação.

## 📄 Licença

Este projeto é de uso educacional.
