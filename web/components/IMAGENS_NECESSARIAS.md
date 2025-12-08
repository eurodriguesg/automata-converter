# 📁 Imagens Necessárias para o Projeto

Para completar o padrão visual do projeto, você precisa adicionar as seguintes imagens na pasta:
`web/components/images/`

## Arquivos Necessários:

### 1. **escola.png**
- **Descrição:** Logo da universidade/escola
- **Onde aparece:** No header (topo da página) com fundo azul
- **Dimensões recomendadas:** 200x60 pixels (altura: 60px)
- **Formato:** PNG com fundo transparente

### 2. **seta.svg**
- **Descrição:** Ícone de seta para o botão "Voltar"
- **Onde aparece:** No canto superior esquerdo, abaixo do header
- **Dimensões recomendadas:** 30x30 pixels
- **Formato:** SVG ou PNG
- **Nota:** A seta será rotacionada 180° automaticamente no CSS

### 3. **favicon.ico** (Opcional)
- **Descrição:** Ícone que aparece na aba do navegador
- **Dimensões:** 16x16 ou 32x32 pixels
- **Formato:** ICO

### 4. **favicon.svg** (Opcional)
- **Descrição:** Versão SVG do favicon
- **Formato:** SVG

### 5. **favicon.png** (Opcional)
- **Descrição:** Versão PNG do favicon para dispositivos Apple
- **Dimensões:** 180x180 pixels
- **Formato:** PNG

## Como Adicionar as Imagens:

1. Copie as imagens do seu projeto de Máquina de Turing:
   ```
   turing-machine/web/components/images/
   ```

2. Cole na pasta do projeto de Autômatos:
   ```
   automata-converter/web/components/images/
   ```

## Comando PowerShell para Copiar Automaticamente:

```powershell
# Copiar todas as imagens do projeto Turing Machine
Copy-Item "C:\Users\elise\OneDrive\DOCUMENTOS\PROJETO\turing-machine\web\components\images\*" -Destination "C:\Users\elise\OneDrive\DOCUMENTOS\PROJETO\automata-converter\web\components\images\" -Recurse
```

## Fallback:

O código HTML já está configurado com `onerror="this.style.display='none'"` nas imagens, então:
- ✅ Se as imagens não existirem, elas simplesmente não aparecerão
- ✅ O site continuará funcionando normalmente
- ✅ Não haverá erros visuais

## Verificar se Funcionou:

Após copiar as imagens, abra o projeto no navegador e verifique:
1. Logo da escola aparece no topo
2. Seta de "Voltar" aparece no canto superior esquerdo
3. Favicon aparece na aba do navegador

---

**Última atualização:** 07/12/2025
