# 🔧 Solução de Problemas - Conversor de Autômatos

## ⚠️ Problema: Interface não funciona ou mostra erros de outro projeto

### Causa:
O navegador está usando **cache antigo** e carregando arquivos de outros projetos.

### Sintomas:
- Erro: `TuringSimulator is not defined`
- Erro: `pinComponent.js`
- Botões não funcionam
- Nada acontece ao clicar em "Converter"

---

## ✅ Solução: Limpar Cache do Navegador

### Opção 1: Atualização Forçada (Mais Rápida)
1. Abra a página no navegador: http://localhost:8000
2. Pressione: **`Ctrl + Shift + R`** (Windows/Linux)
3. Ou: **`Ctrl + F5`** (Windows/Linux)
4. Ou: **`Cmd + Shift + R`** (Mac)

### Opção 2: Limpar Cache Completo (Microsoft Edge)
1. Pressione **`Ctrl + Shift + Delete`**
2. Selecione:
   - ✅ Imagens e arquivos em cache
   - ✅ Cookies e dados do site (se necessário)
3. Intervalo: "Última hora"
4. Clique em **"Limpar agora"**

### Opção 3: Modo Anônimo/Privado
1. **Edge:** `Ctrl + Shift + N`
2. **Chrome:** `Ctrl + Shift + N`
3. **Firefox:** `Ctrl + Shift + P`
4. Acesse: http://localhost:8000

### Opção 4: Ferramentas do Desenvolvedor
1. Pressione **`F12`** para abrir DevTools
2. Clique com botão direito no botão de atualizar
3. Selecione: **"Limpar cache e forçar atualização"**

---

## 🚀 Reiniciar o Servidor

Se o problema persistir, reinicie o servidor:

```powershell
# 1. Pare o servidor (Ctrl+C no terminal onde está rodando)

# 2. Navegue até a pasta do projeto
cd C:\Users\elise\OneDrive\DOCUMENTOS\PROJETO\automata-converter

# 3. Inicie novamente
python server.py
```

---

## 🔍 Verificar se Está Funcionando

Após limpar o cache, você deve ver:

### ✅ No Console do Navegador (F12 → Console):
- **SEM** erros de `TuringSimulator`
- **SEM** erros de `pinComponent.js`
- Requisições para `/api/exemplos` com sucesso

### ✅ Na Interface:
- Botão "Carregar Exemplo" abre modal com 7 exemplos
- Botão "Converter para AFD" funciona
- Seção de resultados aparece após conversão
- Teste de cadeias funciona

---

## 🐛 Debug: Verificar Arquivos Carregados

1. Pressione **`F12`** (DevTools)
2. Vá para aba **"Network"** (Rede)
3. Atualize a página (**`Ctrl + R`**)
4. Verifique os arquivos carregados:
   - ✅ `index.html` (200 OK)
   - ✅ `styles.css?v=2.0` (200 OK)
   - ✅ `app.js?v=2.0` (200 OK)

Se aparecer `304 Not Modified`, faça **`Ctrl + Shift + R`**

---

## 📝 Notas Importantes

### Extensões do Navegador:
Os erros relacionados a:
- `chrome-extension://`
- `pinComponent.js`
- `Tracking Prevention`

São de **extensões do navegador** e **NÃO afetam** o funcionamento do projeto. Você pode ignorá-los com segurança.

### Cache Busting:
Os arquivos agora têm versão:
- `styles.css?v=2.0`
- `app.js?v=2.0`

Isso força o navegador a baixar as versões atualizadas.

---

## 🎯 Teste Rápido

Execute estes passos para confirmar que está funcionando:

1. ✅ Abra: http://localhost:8000
2. ✅ Clique em "Carregar Exemplo"
3. ✅ Selecione "exemplo1.json"
4. ✅ Clique em "Converter para AFD"
5. ✅ Veja os resultados aparecerem
6. ✅ Digite "ab" e clique em "Testar"
7. ✅ Veja "✅ ACEITA" aparecer

---

**Data:** 07/12/2025  
**Versão:** 2.0
