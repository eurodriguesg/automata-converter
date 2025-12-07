# Guia de Instalação e Uso

## 📦 Instalação do Python

### Windows

1. **Baixar Python**:
   - Visite: https://www.python.org/downloads/
   - Baixe a versão mais recente do Python 3 (3.7 ou superior)

2. **Instalar Python**:
   - Execute o instalador baixado
   - ⚠️ **IMPORTANTE**: Marque a opção "Add Python to PATH"
   - Clique em "Install Now"

3. **Verificar instalação**:
   ```powershell
   python --version
   ```
   ou
   ```powershell
   py --version
   ```

### Linux/Mac

Python geralmente já vem instalado. Verifique com:
```bash
python3 --version
```

Se não estiver instalado:
- **Ubuntu/Debian**: `sudo apt install python3`
- **Mac**: `brew install python3`

## 🚀 Executando o Projeto

### Opção 1: Com arquivo de entrada

```powershell
python main.py exemplos/exemplo1.json
```

ou no Linux/Mac:
```bash
python3 main.py exemplos/exemplo1.json
```

### Opção 2: Modo interativo

```powershell
python main.py
```

Depois escolha uma das opções do menu.

## 📝 Exemplos de Uso

### Exemplo 1: AFND que reconhece cadeias terminando com "ab"

```powershell
python main.py exemplos/exemplo1.json
```

Saída esperada:
- Exibe o AFND original
- Mostra o processo de conversão passo a passo
- Exibe o AFD resultante
- Mostra a tabela de transições

### Exemplo 2: AFND com transição épsilon

```powershell
python main.py exemplos/exemplo2.json
```

Este exemplo demonstra como o conversor lida com transições épsilon (ε).

### Exemplo 3: Reconhecimento de subcadeia "000"

```powershell
python main.py exemplos/exemplo3.json
```

## 📊 Estrutura do Arquivo JSON de Entrada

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

### Campos obrigatórios:

- **estados**: Lista com todos os estados do autômato
- **alfabeto**: Lista com os símbolos do alfabeto (não incluir ε)
- **estado_inicial**: Nome do estado inicial
- **estados_finais**: Lista dos estados de aceitação
- **transicoes**: Dicionário de transições
  - Chave: nome do estado
  - Valor: dicionário com símbolos e lista de estados destino
  - Para transições épsilon, use a chave "ε" ou "epsilon"

## 🔧 Testando Cadeias

Após converter um AFND, você pode testar cadeias:

1. Quando perguntado "Deseja testar cadeias no AFD?", responda `s`
2. Digite uma cadeia para testar (ex: "aab")
3. O programa mostrá o caminho percorrido e se a cadeia foi aceita
4. Digite `sair` para encerrar os testes

## 🎯 Algoritmo de Conversão

O conversor implementa o **algoritmo de construção de subconjuntos**:

1. **Inicialização**:
   - Calcula ε-fecho do estado inicial do AFND
   - Este será o estado inicial do AFD

2. **Construção iterativa**:
   - Para cada estado (conjunto) não processado:
     - Para cada símbolo do alfabeto:
       - Calcula MOVER(conjunto, símbolo)
       - Calcula ε-FECHO do resultado
       - Adiciona novo conjunto como estado do AFD

3. **Estados finais**:
   - Um estado do AFD é final se contém pelo menos um estado final do AFND

## 📚 Conceitos Importantes

### AFND (Autômato Finito Não Determinístico)
- Pode ter múltiplas transições para o mesmo símbolo
- Pode ter transições épsilon (sem consumir entrada)
- Mais fácil de construir para algumas linguagens

### AFD (Autômato Finito Determinístico)
- Exatamente uma transição por símbolo
- Não possui transições épsilon
- Mais eficiente para processar entrada

### ε-fecho (Epsilon Closure)
Conjunto de todos os estados alcançáveis a partir de um estado usando apenas transições épsilon.

### Construção de Subconjuntos
Algoritmo que converte AFND em AFD criando estados do AFD que representam conjuntos de estados do AFND.

## ❓ Solução de Problemas

### "Python não encontrado"
- Certifique-se de que Python está instalado
- Verifique se foi adicionado ao PATH durante a instalação
- Reinicie o terminal após a instalação

### "Arquivo não encontrado"
- Verifique o caminho do arquivo
- Use caminhos relativos à pasta do projeto
- No Windows, use barras invertidas `\` ou barras normais `/`

### Erro no arquivo JSON
- Verifique a sintaxe JSON
- Certifique-se de que todos os campos obrigatórios estão presentes
- Use aspas duplas `"` e não simples `'`

## 📖 Referências

- Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). Introduction to Automata Theory, Languages, and Computation.
- Sipser, M. (2012). Introduction to the Theory of Computation.

## 📄 Licença

Projeto desenvolvido para fins educacionais.
