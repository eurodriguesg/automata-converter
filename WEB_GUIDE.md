# 🌐 Interface Web - Conversor de Autômatos

## 🚀 Como Usar a Interface Web

### 1️⃣ Iniciar o Servidor

```powershell
python server.py
```

O servidor iniciará em: **http://localhost:8000**

### 2️⃣ Abrir no Navegador

Abra seu navegador e acesse:
```
http://localhost:8000
```

### 3️⃣ Usar a Interface

#### Opção A: Carregar Exemplo
1. Clique em **"📂 Carregar Exemplo"**
2. Escolha um dos exemplos disponíveis
3. Clique em **"🔄 Converter para AFD"**
4. Visualize o resultado!

#### Opção B: Criar Seu Próprio AFND
1. Cole ou edite o JSON na caixa de texto
2. Clique em **"🔄 Converter para AFD"**
3. Visualize o resultado!

#### Testar Cadeias
1. Após a conversão, role até a seção de testes
2. Digite uma cadeia (ou deixe vazio para ε)
3. Clique em **"▶️ Testar"**
4. Veja se a cadeia foi aceita ou rejeitada!

## 📸 Recursos da Interface

### ✨ Funcionalidades

- ✅ **Editor JSON** com validação automática
- ✅ **Carregar exemplos** predefinidos
- ✅ **Conversão visual** com informações detalhadas
- ✅ **Tabela de transições** formatada
- ✅ **Teste de cadeias** interativo
- ✅ **Salvar AFD** em JSON
- ✅ **Design responsivo** (funciona em mobile)
- ✅ **Interface moderna** e intuitiva

### 📊 O que é Exibido

#### AFND Original
- Estados
- Alfabeto
- Estado inicial
- Estados finais
- Possui transições ε?

#### AFD Resultante
- Estados (possivelmente combinados)
- Alfabeto
- Estado inicial
- Estados finais
- Redução de estados

#### Tabela de Transições
- Visualização clara de todas as transições
- Marcação de estado inicial (→)
- Marcação de estados finais (*)

#### Teste de Cadeias
- Resultado: ACEITA ✅ ou REJEITA ❌
- Caminho percorrido pelo autômato
- Visualização clara do processamento

## 🎨 Características da Interface

### Design Moderno
- Gradiente colorido no fundo
- Cards com sombras suaves
- Animações suaves
- Ícones emoji para facilitar navegação

### Responsiva
- Funciona em desktop, tablet e mobile
- Layout adaptável
- Componentes otimizados

### Intuitiva
- Fluxo claro de uso
- Feedback visual imediato
- Mensagens de erro claras

## 🔧 Formato do JSON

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

### Com Transições Épsilon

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

## 📱 Atalhos e Dicas

### Teclado
- **Enter** no campo de teste: testa a cadeia
- **Ctrl+A** no editor: seleciona todo o JSON

### Dicas
- 💡 Use os exemplos para aprender o formato
- 💡 Deixe o campo vazio para testar cadeia vazia (ε)
- 💡 Clique em "Salvar JSON" para baixar o AFD
- 💡 Use "Limpar" para recomeçar

## 🐛 Solução de Problemas

### Servidor não inicia
```powershell
# Verifique se a porta 8000 está livre
# Ou use outra porta:
python server.py
# E edite o arquivo se necessário
```

### Página não carrega
- Certifique-se de que o servidor está rodando
- Verifique se está acessando http://localhost:8000
- Tente atualizar a página (F5)

### JSON inválido
- Verifique se está usando aspas duplas `"`
- Certifique-se de que não há vírgulas extras
- Use um validador JSON online se necessário

### Conversão falha
- Verifique se todos os campos obrigatórios estão presentes
- Certifique-se de que os estados nas transições existem
- Verifique o console do navegador (F12) para erros

## 🎯 Exemplos de Uso

### Exemplo 1: Teste Rápido
1. Inicie o servidor: `python server.py`
2. Abra: http://localhost:8000
3. Clique em "Carregar Exemplo" → exemplo1.json
4. Clique em "Converter para AFD"
5. Teste cadeias: "ab", "aab", "a", "ba"

### Exemplo 2: Criar Seu AFND
1. Inicie o servidor
2. Cole seu JSON no editor
3. Clique em "Converter"
4. Analise a tabela de transições
5. Teste suas cadeias

### Exemplo 3: Demonstração
1. Inicie o servidor
2. Carregue exemplo2.json (com ε)
3. Mostre como as transições ε são tratadas
4. Demonstre o teste de cadeias

## 📊 API Endpoints (Avançado)

Se você quiser integrar com outras ferramentas:

### GET /api/exemplos
Retorna lista de exemplos disponíveis

### GET /api/exemplo/{nome}
Carrega um exemplo específico

### POST /api/converter
Converte AFND para AFD
```json
Request: { "estados": [...], "alfabeto": [...], ... }
Response: { "sucesso": true, "afnd": {...}, "afd": {...} }
```

### POST /api/testar-cadeia
Testa uma cadeia no AFD
```json
Request: { "afd": {...}, "cadeia": "ab" }
Response: { "sucesso": true, "aceita": true, "caminho": [...] }
```

## 🎓 Para Apresentações

### Demo Rápida (2 min)
```powershell
# Terminal 1
python server.py

# Navegador
# 1. Abrir localhost:8000
# 2. Carregar exemplo1.json
# 3. Converter
# 4. Mostrar tabela
# 5. Testar "ab" e "a"
```

### Demo Completa (5 min)
```powershell
# 1. Mostrar interface
# 2. Explicar seções
# 3. Carregar exemplo com ε
# 4. Converter e explicar
# 5. Mostrar tabela de transições
# 6. Testar várias cadeias
# 7. Salvar JSON
```

## 🎨 Personalização

### Mudar Porta
Edite `server.py`, linha final:
```python
iniciar_servidor(porta=3000)  # Sua porta aqui
```

### Mudar Cores
Edite `web/styles.css`, variáveis CSS no topo:
```css
:root {
    --primary-color: #seu-cor-aqui;
    --bg-color: #sua-cor-aqui;
}
```

## 📚 Estrutura dos Arquivos Web

```
web/
├── index.html      # Interface principal
├── styles.css      # Estilos e design
└── app.js          # Lógica e interações

server.py           # Servidor backend
```

## 🎉 Vantagens da Interface Web

- ✅ **Mais fácil de usar** que linha de comando
- ✅ **Visual e intuitiva**
- ✅ **Teste rápido** de múltiplas cadeias
- ✅ **Perfeita para demonstrações**
- ✅ **Não precisa ficar editando arquivos**
- ✅ **Resultados imediatos**

## 🚀 Próximos Passos

Agora você pode:
1. Testar todos os exemplos na interface
2. Criar seus próprios AFNDs
3. Experimentar com transições épsilon
4. Demonstrar para sua turma/professor
5. Usar para estudar teoria da computação

---

**Servidor rodando em**: http://localhost:8000  
**Pressione Ctrl+C** no terminal para parar o servidor
