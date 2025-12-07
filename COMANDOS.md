# 🎯 Comandos Úteis - Conversor de Autômatos

## 📋 Comandos Básicos

### Executar o Conversor
```powershell
# Com arquivo específico
python main.py exemplos/exemplo1.json

# Modo interativo
python main.py
```

### Executar Testes
```powershell
# Todos os testes
python test_conversor.py

# Verificar se tudo está funcionando
python test_conversor.py && echo "✅ Projeto OK!"
```

### Ver Estrutura do Projeto
```powershell
tree /F /A
```

## 🔍 Testando Cada Exemplo

### Exemplo 1: Termina com "ab"
```powershell
python main.py exemplos/exemplo1.json
```
**Teste**: Digite "ab", "aab", "bab" (devem aceitar)

### Exemplo 2: Com Transições Épsilon
```powershell
python main.py exemplos/exemplo2.json
```
**Teste**: Digite "b", "ab", "ba" (devem aceitar)

### Exemplo 3: Contém "000"
```powershell
python main.py exemplos/exemplo3.json
```
**Teste**: Digite "000", "1000", "0001" (devem aceitar)

## 📝 Criar Seu Próprio AFND

### Template JSON
```json
{
  "estados": ["q0", "q1", "q2"],
  "alfabeto": ["a", "b"],
  "estado_inicial": "q0",
  "estados_finais": ["q2"],
  "transicoes": {
    "q0": {
      "a": ["q1"]
    },
    "q1": {
      "b": ["q2"]
    },
    "q2": {}
  }
}
```

### Salvar e Executar
```powershell
# Criar arquivo
notepad meu_afnd.json

# Executar
python main.py meu_afnd.json
```

## 🧪 Workflow Completo

### 1. Criar AFND
```powershell
notepad exemplos/meu_exemplo.json
```

### 2. Converter
```powershell
python main.py exemplos/meu_exemplo.json
```

### 3. Salvar AFD
Quando perguntado, responda: `s`

### 4. Testar Cadeias
Quando perguntado, responda: `s`
Digite cadeias para testar

## 🐛 Debug e Verificação

### Ver Processo Detalhado
O programa já exibe o processo passo a passo por padrão!

### Verificar AFD Salvo
```powershell
notepad exemplos/exemplo1_afd.json
```

### Comparar AFND e AFD
```powershell
# AFND original
type exemplos/exemplo1.json

# AFD resultante
type exemplos/exemplo1_afd.json
```

## 📊 Análise de Resultados

### Contar Estados
```powershell
# Ver quantos estados foram gerados
python main.py exemplos/exemplo1.json | findstr "Total de estados"
```

### Verificar Testes
```powershell
# Ver resumo dos testes
python test_conversor.py | findstr "Taxa de sucesso"
```

## 🔧 Manutenção

### Limpar Arquivos Gerados
```powershell
# Remover AFDs gerados
del exemplos\*_afd.json

# Limpar cache Python
rmdir /S /Q __pycache__
```

### Verificar Versão Python
```powershell
python --version
```

### Reinstalar (se necessário)
```powershell
# Não há dependências externas!
# Apenas certifique-se de ter Python instalado
```

## 📚 Documentação

### Abrir Documentação
```powershell
# README principal
notepad README.md

# Guia de instalação
notepad INSTALACAO.md

# Teoria completa
notepad TEORIA.md

# Guia rápido
notepad GUIA_RAPIDO.md

# Apresentação
notepad APRESENTACAO.md
```

## 🎓 Para Demonstração/Apresentação

### Script de Demonstração
```powershell
# 1. Mostrar estrutura
tree /F /A

# 2. Executar exemplo
python main.py exemplos/exemplo1.json

# 3. Mostrar testes
python test_conversor.py

# 4. Ver código (opcional)
notepad conversor.py
```

### Demonstração Rápida (2 min)
```powershell
echo "=== DEMONSTRAÇÃO DO CONVERSOR ==="
python main.py exemplos/exemplo1.json
# Responder: n (não salvar)
# Responder: n (não testar)
```

### Demonstração Completa (5 min)
```powershell
echo "=== DEMONSTRAÇÃO COMPLETA ==="
python main.py exemplos/exemplo1.json
# Responder: s (salvar)
# Responder: s (testar)
# Testar: ab, aab, a, ba
# Digite: sair
python test_conversor.py
```

## ⚡ Atalhos Úteis

### Executar Tudo de Uma Vez
```powershell
# Testar todos os exemplos
python main.py exemplos/exemplo1.json; python main.py exemplos/exemplo2.json; python main.py exemplos/exemplo3.json
```

### Verificação Completa
```powershell
# Verificar que tudo está OK
python test_conversor.py
```

## 🎯 Checklist de Entrega

```powershell
# 1. Verificar Python
python --version

# 2. Executar testes
python test_conversor.py

# 3. Testar um exemplo
python main.py exemplos/exemplo1.json

# 4. Ver estrutura
tree /F /A

# ✅ Se tudo funcionar, está pronto!
```

## 💡 Dicas

### Atalhos PowerShell
- `Ctrl + C`: Interromper programa
- `↑` (seta cima): Comando anterior
- `Tab`: Auto-completar
- `cls`: Limpar tela

### Organização
```powershell
# Criar pasta para outputs
mkdir outputs
# Mover AFDs gerados
move exemplos\*_afd.json outputs\
```

## 🚀 Performance

### Testar com AFND Maior
```json
// Criar AFND com mais estados
{
  "estados": ["q0", "q1", "q2", "q3", "q4"],
  "alfabeto": ["a", "b"],
  ...
}
```

### Medir Tempo
```powershell
Measure-Command { python main.py exemplos/exemplo1.json }
```

## 📞 Suporte

### Verificar Problemas
```powershell
# Testar Python
python --version

# Testar arquivo
python -m json.tool exemplos/exemplo1.json

# Ver erros detalhados
python main.py exemplos/exemplo1.json 2>&1
```

---

## 🎉 Comandos mais Importantes

```powershell
# Executar conversor
python main.py exemplos/exemplo1.json

# Executar testes
python test_conversor.py

# Ver estrutura
tree /F /A
```

**Esses 3 comandos são suficientes para demonstrar o projeto completo!**
