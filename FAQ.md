# ❓ FAQ - Perguntas Frequentes

## Sobre Cadeia Vazia (ε)

### ❓ Por que a cadeia vazia é rejeitada em alguns exemplos?

**Resposta**: A cadeia vazia (ε) só é aceita pelo AFD se o **estado inicial for também um estado final**.

#### Exemplo 1 - REJEITA ε
```json
{
  "estado_inicial": "q0",
  "estados_finais": ["q2"]
}
```
- q0 (inicial) **≠** q2 (final)
- Cadeia vazia: fica em q0
- q0 não é final → **REJEITA** ✅

#### Exemplo 4 - ACEITA ε
```json
{
  "estado_inicial": "q0",
  "estados_finais": ["q0"]
}
```
- q0 é tanto inicial quanto final
- Cadeia vazia: fica em q0
- q0 é final → **ACEITA** ✅

### ❓ E no caso de transições épsilon?

Quando há transições épsilon (ε), o AFD resultante considera o **ε-fecho** do estado inicial.

#### Exemplo
```json
AFND:
  q0 --ε--> q1
  q2 é final

AFD após conversão:
  Estado inicial = {q0, q1}
  
Se {q0, q1} contém q2? NÃO
Então cadeia vazia → REJEITA ✅
```

### ❓ Como testar cadeia vazia?

**Na Interface Web:**
- Deixe o campo vazio e clique em "Testar"

**Na Linha de Comando:**
- Digite uma string vazia quando perguntado

**O que acontece:**
1. Autômato fica no estado inicial
2. Não processa nenhum símbolo
3. Verifica se está em estado final
4. Retorna ACEITA ou REJEITA

## Sobre Conversão AFND → AFD

### ❓ Por que o AFD tem mais estados que o AFND?

Nem sempre tem! Depende do caso:

- **Menos estados**: Quando há estados inalcançáveis no AFND
- **Mesmos estados**: Quando o AFND já é quase determinístico
- **Mais estados**: Quando há muito não-determinismo

**Exemplo:**
```
AFND: 3 estados
AFD: 3 estados (exemplo1)

AFND: 3 estados  
AFD: 2 estados (exemplo2)

AFND: 4 estados
AFD: 4 estados (exemplo3)
```

### ❓ O que significa {q0,q1} no AFD?

É um **estado composto** que representa: "o AFND pode estar simultaneamente em q0 OU em q1".

**Exemplo:**
```
AFND tem transições:
  δ(q0, a) = {q0, q1}  ← não-determinístico!

AFD tem estado:
  {q0,q1} → representa "q0 E q1 ao mesmo tempo"
```

### ❓ Como funciona o ε-fecho?

**ε-fecho(q)** = todos os estados alcançáveis a partir de q usando **apenas transições ε**.

**Exemplo:**
```
q0 --ε--> q1 --ε--> q2

ε-fecho(q0) = {q0, q1, q2}
ε-fecho(q1) = {q1, q2}
ε-fecho(q2) = {q2}
```

## Sobre Testes

### ❓ Como sei se meu AFND está correto?

1. **Teste cadeias conhecidas** que devem aceitar
2. **Teste cadeias conhecidas** que devem rejeitar
3. **Verifique a tabela de transições** do AFD
4. **Compare com o esperado**

### ❓ Cadeia "ab" aceita mas "ba" rejeita. Por quê?

Depende da linguagem que o autômato reconhece!

**Exemplo 1**: Reconhece cadeias que **terminam com "ab"**
- "ab" → ACEITA ✅ (termina com "ab")
- "aab" → ACEITA ✅ (termina com "ab")
- "ba" → REJEITA ❌ (termina com "a")

### ❓ Onde vejo o caminho que o autômato percorreu?

**Na interface web:**
- Após testar uma cadeia, aparece a seção "Caminho"
- Mostra: q0 → q1 → q2

**Na linha de comando:**
- Exibe o caminho quando você testa uma cadeia

## Sobre a Interface Web

### ❓ O servidor não inicia. O que fazer?

**Erro: Porta já em uso**
```powershell
# Mate o processo na porta 8000
netstat -ano | findstr :8000
taskkill /PID [número] /F

# Ou edite server.py para usar outra porta
```

**Erro: Python não encontrado**
```powershell
# Verifique a instalação
python --version

# Ou use python3
python3 server.py
```

### ❓ JSON inválido. Como corrigir?

**Erros comuns:**

❌ Aspas simples:
```json
{'estados': ['q0']}
```

✅ Aspas duplas:
```json
{"estados": ["q0"]}
```

❌ Vírgula extra:
```json
{
  "estados": ["q0"],
}
```

✅ Sem vírgula no final:
```json
{
  "estados": ["q0"]
}
```

### ❓ Posso usar a interface offline?

Sim! O servidor roda localmente (localhost). Não precisa de internet.

## Sobre Teoria

### ❓ AFND e AFD reconhecem as mesmas linguagens?

**Sim!** Todo AFND pode ser convertido em um AFD equivalente.

**Teorema**: Para toda linguagem regular L:
- Existe um AFND que reconhece L
- Existe um AFD que reconhece L
- São equivalentes!

### ❓ Por que converter AFND em AFD?

**Vantagens do AFD:**
- ✅ Processamento mais rápido: O(|w|)
- ✅ Implementação mais simples
- ✅ Menos ambiguidade
- ✅ Melhor para implementação em hardware

**Vantagens do AFND:**
- ✅ Mais intuitivo para modelar
- ✅ Pode ter menos estados
- ✅ Mais fácil de construir manualmente

### ❓ O que é construção de subconjuntos?

É o **algoritmo** usado para converter AFND em AFD.

**Ideia:**
1. Cada estado do AFD = um **conjunto** de estados do AFND
2. Se AFND pode estar em {q0, q1}, AFD tem estado {q0,q1}
3. Garante determinismo

## Sobre Exemplos

### ❓ Qual exemplo devo usar para aprender?

**Iniciante:**
- `exemplo1.json` - Simples, sem ε

**Intermediário:**
- `exemplo2.json` - Com transições ε
- `exemplo4.json` - Aceita cadeia vazia

**Avançado:**
- `exemplo3.json` - Reconhece padrão
- Crie seu próprio!

### ❓ Como criar meu próprio AFND?

**Passo a passo:**

1. **Defina a linguagem**
   - Ex: "Cadeias que contêm 'ab'"

2. **Desenhe o autômato**
   ```
   q0 --a--> q1
   q1 --b--> q2 (final)
   ```

3. **Converta para JSON**
   ```json
   {
     "estados": ["q0", "q1", "q2"],
     "alfabeto": ["a", "b"],
     "estado_inicial": "q0",
     "estados_finais": ["q2"],
     "transicoes": {
       "q0": {"a": ["q1"]},
       "q1": {"b": ["q2"]},
       "q2": {}
     }
   }
   ```

4. **Teste na interface!**

## Dúvidas Específicas

### ❓ Posso ter múltiplos estados iniciais?

**Não!** Um autômato finito tem **exatamente um** estado inicial.

Se precisar de múltiplos pontos de partida, use uma transição ε de um novo estado inicial.

### ❓ Posso ter zero estados finais?

**Tecnicamente sim**, mas esse autômato rejeitaria **todas** as cadeias (linguagem vazia ∅).

### ❓ ε e epsilon são a mesma coisa?

**Sim!** O conversor aceita ambas as notações:
- `"ε"` (símbolo épsilon)
- `"epsilon"` (palavra)

## Problemas Comuns

### Estado não encontrado nas transições

**Erro**: Estado x referenciado mas não declarado

**Solução**: Verifique se todos os estados estão em `"estados"`

### Símbolo não no alfabeto

**Erro**: Símbolo y usado mas não declarado

**Solução**: Adicione o símbolo em `"alfabeto"`

### Conversão muito lenta

**Causa**: AFND com muito não-determinismo

**Solução**: Normal! AFD pode ter 2^n estados no pior caso

---

## 💡 Dica Final

**Cadeia vazia rejeitada = NORMAL!**

Só é aceita se q_inicial ∈ F (estado inicial for final).

Teste com `exemplo4.json` para ver cadeia vazia aceita! ✅
