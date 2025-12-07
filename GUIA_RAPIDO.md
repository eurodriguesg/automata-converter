# 🚀 Guia Rápido - Conversor de Autômatos

## ⚡ Início Rápido (5 minutos)

### 1️⃣ Verificar Python
```powershell
python --version
```
✅ Se mostrar "Python 3.x.x", você está pronto!

### 2️⃣ Executar um Exemplo
```powershell
python main.py exemplos/exemplo1.json
```

### 3️⃣ Ver o Resultado
O programa vai:
- Mostrar o AFND original
- Converter para AFD passo a passo
- Exibir a tabela de transições
- Permitir testar cadeias

## 📝 Comandos Úteis

### Converter e salvar
```powershell
python main.py exemplos/exemplo1.json
# Responda 's' quando perguntado se deseja salvar
```

### Modo interativo
```powershell
python main.py
# Escolha opção 1 ou 2 do menu
```

### Executar testes
```powershell
python test_conversor.py
```

## 📂 Exemplos Disponíveis

| Arquivo | Descrição | Tamanho |
|---------|-----------|---------|
| `exemplo1.json` | Termina com "ab" | 3 estados |
| `exemplo2.json` | Com transições ε | 3 estados |
| `exemplo3.json` | Contém "000" | 4 estados |

## 🎯 Testando Cadeias

Após a conversão:
1. Digite 's' quando perguntado sobre testar cadeias
2. Digite uma cadeia (ex: "aab")
3. Veja o caminho e se foi aceita
4. Digite 'sair' para encerrar

## 💡 Exemplo de Sessão Completa

```powershell
PS> python main.py exemplos/exemplo1.json

# Visualiza AFND original
=== AFND ===
Estados: ['q0', 'q1', 'q2']
...

# Acompanha conversão
INICIANDO CONVERSÃO...
Passo 1: Processando estado q0
...

# Vê AFD resultante
=== AFD ===
Estados: ['q0', '{q0,q1}', '{q0,q2}']
...

# Tabela visual
Estado               | a               | b
→ q0                 | {q0,q1}         | q0
...

# Salvar? s
AFD salvo em: exemplos/exemplo1_afd.json

# Testar? s
Digite uma cadeia: ab
Resultado: ACEITA ✅

Digite uma cadeia: a
Resultado: REJEITA ❌

Digite uma cadeia: sair
```

## 📚 Documentação

| Arquivo | Conteúdo |
|---------|----------|
| `README.md` | Visão geral do projeto |
| `INSTALACAO.md` | Guia de instalação completo |
| `TEORIA.md` | Fundamentação teórica |
| `RESUMO_PROJETO.md` | Status e features |

## ❓ Problemas Comuns

### Python não encontrado
```powershell
# Instalar Python de: https://python.org
# ⚠️ Marcar "Add Python to PATH"
```

### Arquivo não encontrado
```powershell
# Certifique-se de estar na pasta correta
cd "C:\Users\elise\OneDrive\DOCUMENTOS\PROJETO\automata-converter"
```

### Erro no JSON
```json
// ✅ Correto - use aspas duplas
{"estados": ["q0"]}

// ❌ Errado - não use aspas simples
{'estados': ['q0']}
```

## 🎓 Para seu Trabalho

### Estrutura de Entrega
```
✅ Código fonte completo (*.py)
✅ Exemplos funcionais (*.json)
✅ Documentação (*.md)
✅ Testes (test_conversor.py)
```

### Demonstração
```powershell
# 1. Mostrar AFND
python main.py exemplos/exemplo1.json

# 2. Explicar o processo de conversão

# 3. Testar cadeias

# 4. Mostrar testes passando
python test_conversor.py
```

## 📊 Features Principais

✅ Conversão AFND → AFD  
✅ Suporte a transições ε  
✅ Interface interativa  
✅ Testes automatizados  
✅ Documentação completa  
✅ 100% funcional  

## 🏆 Checklist de Entrega

- [x] Código implementado
- [x] Algoritmo correto
- [x] Exemplos funcionando
- [x] Testes passando
- [x] Documentação pronta
- [x] README claro
- [x] Projeto testado

## 💪 Você está pronto!

O projeto está **completo e funcional**. Basta executar e demonstrar! 🎉

---

**Tempo estimado de demonstração**: 5-10 minutos  
**Taxa de sucesso dos testes**: 100% ✅  
**Status**: Pronto para entrega 🚀
