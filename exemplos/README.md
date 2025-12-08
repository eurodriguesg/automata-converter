# Exemplos de AFNDs

Esta pasta contém exemplos de Autômatos Finitos Não Determinísticos para teste.

## exemplo1.json
**Descrição**: AFND que reconhece cadeias sobre {a, b} que terminam com "ab"

**Linguagem**: L = {w | w termina com "ab"}

**Características**:
- Não determinismo em q0 com símbolo 'a'
- Estado q0 tem duas transições com 'a': para q0 e para q1

**Exemplos de cadeias**:
- ✅ Aceita: "ab", "aab", "bab", "aaab"
- ❌ Rejeita: "a", "b", "aa", "ba"

---

## exemplo2.json
**Descrição**: AFND com transição épsilon (ε)

**Linguagem**: L = {w | w é da forma a*b(a|b)*}

**Características**:
- Possui transição épsilon de q0 para q1
- Permite transição sem consumir símbolo
- q2 é estado sumidouro que aceita qualquer entrada

**Exemplos de cadeias**:
- ✅ Aceita: "b", "ab", "aab", "ba", "baa"
- ❌ Rejeita: "a", "aa", "aaa"

---

## exemplo3.json
**Descrição**: AFND que reconhece cadeias binárias contendo "000" como subcadeia

**Linguagem**: L = {w | w contém "000" como subcadeia}

**Características**:
- Não determinismo no estado q0 com '0'
- Reconhece três zeros consecutivos

**Exemplos de cadeias**:
- ✅ Aceita: "000", "1000", "0001", "10001"
- ❌ Rejeita: "0", "01", "10", "0101"

---

## exemplo4.json
**Descrição**: AFND que aceita a cadeia vazia e cadeias com número par de símbolos

**Linguagem**: L = {ε, ab, abab, ababab, ...}

**Características**:
- **Estado inicial é também final** (aceita cadeia vazia!)
- Ciclo: q0 → q1 → q0

**Exemplos de cadeias**:
- ✅ Aceita: "" (vazia), "ab", "abab", "ababab"
- ❌ Rejeita: "a", "b", "aba", "ababa"

**💡 Use este exemplo para entender como cadeia vazia funciona!**

---

## Como usar

Execute o conversor com qualquer exemplo:

```bash
python main.py exemplos/exemplo1.json
```

Ou use o modo interativo e escolha a opção 2 para carregar exemplos.
