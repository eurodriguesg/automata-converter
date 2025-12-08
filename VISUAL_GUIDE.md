# 📸 Guia Visual da Interface Web

## 🎨 Tour pela Interface

### 1. Tela Inicial

```
╔════════════════════════════════════════════════════════════╗
║          🔄 Conversor de Autômatos                         ║
║     AFND → AFD usando Construção de Subconjuntos          ║
╚════════════════════════════════════════════════════════════╝

┌─────────────────────┬─────────────────────┐
│  📝 Entrada - AFND  │  ✅ Saída - AFD     │
│                     │                     │
│  [Carregar Exemplo] │  [Salvar JSON]      │
│  [Limpar]           │                     │
│                     │                     │
│  ┌─────────────┐    │  (Resultado após    │
│  │   Editor    │    │   conversão)        │
│  │    JSON     │    │                     │
│  │             │    │                     │
│  └─────────────┘    │                     │
│                     │                     │
│  [🔄 Converter]     │                     │
└─────────────────────┴─────────────────────┘
```

### 2. Carregando Exemplo

Ao clicar em "📂 Carregar Exemplo", aparece modal:

```
╔═══════════════════════════════════╗
║  📂 Selecione um Exemplo      [X] ║
╠═══════════════════════════════════╣
║                                   ║
║  ┌─────────────────────────────┐  ║
║  │ 📄 exemplo1.json            │  ║
║  │ Termina com "ab"            │  ║
║  └─────────────────────────────┘  ║
║                                   ║
║  ┌─────────────────────────────┐  ║
║  │ 📄 exemplo2.json            │  ║
║  │ Com transições ε            │  ║
║  └─────────────────────────────┘  ║
║                                   ║
║  ┌─────────────────────────────┐  ║
║  │ 📄 exemplo3.json            │  ║
║  │ Contém "000"                │  ║
║  └─────────────────────────────┘  ║
║                                   ║
╚═══════════════════════════════════╝
```

### 3. Editor Preenchido

```
📝 Entrada - AFND    [Carregar Exemplo] [Limpar]

┌────────────────────────────────────────┐
│ {                                      │
│   "estados": ["q0", "q1", "q2"],      │
│   "alfabeto": ["a", "b"],             │
│   "estado_inicial": "q0",             │
│   "estados_finais": ["q2"],           │
│   "transicoes": {                     │
│     "q0": {                           │
│       "a": ["q0", "q1"],              │
│       "b": ["q0"]                     │
│     },                                │
│     "q1": {                           │
│       "b": ["q2"]                     │
│     },                                │
│     "q2": {}                          │
│   }                                   │
│ }                                      │
└────────────────────────────────────────┘

        [🔄 Converter para AFD]
```

### 4. Convertendo (Loading)

```
✅ Saída - AFD

┌────────────────────────────────────────┐
│                                        │
│          ⚙️ (spinner girando)          │
│                                        │
│           Convertendo...               │
│                                        │
└────────────────────────────────────────┘
```

### 5. Resultado da Conversão

```
✅ Saída - AFD                    [💾 Salvar JSON]

╔══════════════════════════════════════════════╗
║          📊 AFND Original                    ║
╠══════════════════════════════════════════════╣
║  Estados:        {q0, q1, q2}                ║
║  Alfabeto:       {a, b}                      ║
║  Estado inicial: q0                          ║
║  Estados finais: {q2}                        ║
║  Transições ε:   [Não]                       ║
╚══════════════════════════════════════════════╝

╔══════════════════════════════════════════════╗
║          📊 AFD Resultante                   ║
╠══════════════════════════════════════════════╣
║  Estados:        {q0, {q0,q1}, {q0,q2}}      ║
║  Alfabeto:       {a, b}                      ║
║  Estado inicial: q0                          ║
║  Estados finais: {{q0,q2}}                   ║
║  Redução:        [3 → 3 estados]             ║
╚══════════════════════════════════════════════╝

╔══════════════════════════════════════════════╗
║      📋 Tabela de Transições do AFD          ║
╠══════════════════════════════════════════════╣
║  Estado      │    a       │    b             ║
║──────────────┼────────────┼──────────────────║
║  → q0        │ {q0,q1}    │ q0               ║
║  {q0,q1}     │ {q0,q1}    │ {q0,q2}          ║
║  * {q0,q2}   │ {q0,q1}    │ q0               ║
║                                              ║
║  Legenda: → estado inicial | * estado final  ║
╚══════════════════════════════════════════════╝
```

### 6. Teste de Cadeias

```
╔══════════════════════════════════════════════╗
║          🧪 Testar Cadeias                   ║
╠══════════════════════════════════════════════╣
║                                              ║
║  [Digite cadeia aqui...]  [▶️ Testar]       ║
║                                              ║
║  ┌──────────────────────────────────────┐   ║
║  │  ✅ ACEITA                           │   ║
║  │                                      │   ║
║  │  Cadeia: "ab"                        │   ║
║  │  Caminho:                            │   ║
║  │  ┌────────────────────────────────┐  │   ║
║  │  │ q0 → {q0,q1} → {q0,q2}         │  │   ║
║  │  └────────────────────────────────┘  │   ║
║  └──────────────────────────────────────┘   ║
╚══════════════════════════════════════════════╝
```

### 7. Teste Rejeitado

```
║  ┌──────────────────────────────────────┐   ║
║  │  ❌ REJEITA                          │   ║
║  │                                      │   ║
║  │  Cadeia: "a"                         │   ║
║  │  Caminho:                            │   ║
║  │  ┌────────────────────────────────┐  │   ║
║  │  │ q0 → {q0,q1}                   │  │   ║
║  │  └────────────────────────────────┘  │   ║
║  └──────────────────────────────────────┘   ║
```

## 🎨 Cores e Estilo

### Esquema de Cores

```
🔵 Primária (Azul):    #2563eb
💜 Secundária (Roxo):  #764ba2
✅ Sucesso (Verde):    #10b981
❌ Erro (Vermelho):    #ef4444
⚠️ Aviso (Amarelo):    #f59e0b
```

### Gradientes

**Header**: Azul → Azul Escuro
```
linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%)
```

**Background**: Roxo → Lilás
```
linear-gradient(135deg, #667eea 0%, #764ba2 100%)
```

### Componentes Visuais

#### Botões
- **Primário**: Azul, texto branco, hover com sombra
- **Secundário**: Cinza, texto branco
- **Efeito hover**: Levanta 2px com sombra

#### Cards
- Fundo branco
- Bordas arredondadas (12px)
- Sombra suave
- Animação fade-in

#### Tabela
- Cabeçalho cinza claro
- Linhas com hover
- Bordas sutis
- Estados marcados com cores

## 📱 Responsividade

### Desktop (> 1024px)
```
┌─────────────────────────────────────────┐
│          Header (largura total)        │
├─────────────┬───────────────────────────┤
│   Entrada   │        Saída              │
│   (50%)     │        (50%)              │
│             │                           │
└─────────────┴───────────────────────────┘
```

### Tablet/Mobile (< 1024px)
```
┌─────────────────────────────────────────┐
│          Header (largura total)        │
├─────────────────────────────────────────┤
│          Entrada (100%)                │
│                                        │
├─────────────────────────────────────────┤
│          Saída (100%)                  │
│                                        │
└─────────────────────────────────────────┘
```

## 🎭 Estados da Interface

### 1. Inicial (Vazia)
- Editor vazio com placeholder
- Botão "Converter" habilitado
- Seção de resultado oculta
- Botão "Salvar" desabilitado

### 2. Carregando
- Spinner animado
- Mensagem "Convertendo..."
- Botões desabilitados

### 3. Sucesso
- Resultado exibido
- Animação fade-in
- Botão "Salvar" habilitado
- Scroll automático para resultado

### 4. Erro
- Mensagem de erro em vermelho
- Borda do editor fica vermelha
- Resultado permanece oculto

### 5. Testando Cadeia
- Campo de input focado
- Resultado aparece abaixo
- Verde para aceita, vermelho para rejeita
- Caminho destacado

## 🎯 Interações do Usuário

### Fluxo Principal
```
1. [Usuário] Clica "Carregar Exemplo"
   ↓
2. [Sistema] Abre modal com lista
   ↓
3. [Usuário] Seleciona exemplo
   ↓
4. [Sistema] Preenche editor
   ↓
5. [Usuário] Clica "Converter"
   ↓
6. [Sistema] Mostra loading
   ↓
7. [Sistema] Processa no backend
   ↓
8. [Sistema] Exibe resultado
   ↓
9. [Usuário] Testa cadeias
   ↓
10. [Sistema] Mostra aceita/rejeita
```

### Fluxo Alternativo
```
1. [Usuário] Digita/Cola JSON
   ↓
2. [Usuário] Clica "Converter"
   ↓
3. [Sistema] Valida JSON
   ↓
4a. [Sistema] Se válido → Converte
4b. [Sistema] Se inválido → Mostra erro
```

## 🎨 Elementos Visuais Especiais

### Ícones Emoji
- 🔄 Converter
- 📂 Carregar
- 🗑️ Limpar
- 💾 Salvar
- ▶️ Testar
- ✅ Aceita
- ❌ Rejeita
- 📊 Informações
- 🧪 Teste

### Badges
- 🟢 Verde: Sucesso/Sim
- 🔵 Azul: Info/Não

### Marcadores de Estado
- **→** Estado inicial (azul)
- ***** Estado final (verde)
- **→*** Estado inicial e final

## 💫 Animações

### Fade In
- Cards aparecem suavemente
- Duração: 0.5s
- Easing: ease-out

### Hover
- Botões levantam 2px
- Duração: 0.3s
- Adiciona sombra

### Spinner
- Rotação contínua
- 360° por segundo
- Suave e fluido

### Modal
- Fade in do overlay
- Slide in do conteúdo
- Smooth e profissional

## 📐 Dimensões

### Containers
- **Max-width**: 1400px
- **Padding**: 40px (desktop), 20px (mobile)
- **Gap**: 30px entre colunas

### Cards
- **Border-radius**: 12px
- **Padding**: 25px
- **Margin-bottom**: 20px

### Inputs
- **Padding**: 12px
- **Border-radius**: 8px
- **Font-size**: 14px (mono)

### Botões
- **Padding**: 12px 24px
- **Border-radius**: 8px
- **Font-size**: 1rem

## 🎨 Tipografia

### Fontes
```css
font-family: -apple-system, BlinkMacSystemFont, 
             'Segoe UI', Roboto, 'Helvetica Neue', 
             Arial, sans-serif;
```

### Editor/Código
```css
font-family: 'Courier New', monospace;
```

### Tamanhos
- **H1**: 2.5rem
- **H2**: 1.5rem
- **H3**: 1.2rem
- **Body**: 1rem
- **Small**: 0.9rem

---

## 🎉 Resultado Visual

A interface é:
- ✅ **Moderna**: Design atual com gradientes
- ✅ **Limpa**: Espaçamento adequado
- ✅ **Intuitiva**: Fluxo claro de uso
- ✅ **Profissional**: Acabamento polido
- ✅ **Responsiva**: Funciona em todos os tamanhos
- ✅ **Acessível**: Cores contrastantes, texto legível

**Perfeita para demonstrações acadêmicas!** 🎓
