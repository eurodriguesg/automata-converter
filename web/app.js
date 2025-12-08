// Estado da Aplicação
let afdAtual = null;

// Elementos do DOM
const inputAFND = document.getElementById('inputAFND');
const inputError = document.getElementById('inputError');
const btnConverter = document.getElementById('btnConverter');
const btnLimpar = document.getElementById('btnLimpar');
const btnExemplos = document.getElementById('btnExemplos');
const btnSalvar = document.getElementById('btnSalvar');
const loading = document.getElementById('loading');
const resultado = document.getElementById('resultado');
const infoAFND = document.getElementById('infoAFND');
const infoAFD = document.getElementById('infoAFD');
const tabelaTransicoes = document.getElementById('tabelaTransicoes');
const inputCadeia = document.getElementById('inputCadeia');
const btnTestar = document.getElementById('btnTestar');
const resultadoTeste = document.getElementById('resultadoTeste');
const modalExemplos = document.getElementById('modalExemplos');
const listaExemplos = document.getElementById('listaExemplos');

// Event Listeners
btnConverter.addEventListener('click', converterAFND);
btnLimpar.addEventListener('click', limparCampos);
btnExemplos.addEventListener('click', abrirModalExemplos);
btnSalvar.addEventListener('click', salvarAFD);
btnTestar.addEventListener('click', testarCadeia);
inputCadeia.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') testarCadeia();
});

// Fechar modal
document.querySelector('.close').addEventListener('click', () => {
    modalExemplos.style.display = 'none';
});
window.addEventListener('click', (e) => {
    if (e.target === modalExemplos) {
        modalExemplos.style.display = 'none';
    }
});

// Carregar exemplos ao iniciar
carregarExemplos();

// Funções

async function converterAFND() {
    // Validar entrada
    const jsonTexto = inputAFND.value.trim();
    if (!jsonTexto) {
        mostrarErro('Por favor, insira um AFND em formato JSON');
        return;
    }

    // Validar JSON
    let dadosAFND;
    try {
        dadosAFND = JSON.parse(jsonTexto);
    } catch (e) {
        mostrarErro('JSON inválido: ' + e.message);
        return;
    }

    // Validar campos obrigatórios
    const camposObrigatorios = ['estados', 'alfabeto', 'estado_inicial', 'estados_finais', 'transicoes'];
    for (const campo of camposObrigatorios) {
        if (!(campo in dadosAFND)) {
            mostrarErro(`Campo obrigatório ausente: ${campo}`);
            return;
        }
    }

    esconderErro();
    mostrarLoading(true);

    try {
        const response = await fetch('/api/converter', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(dadosAFND)
        });

        const data = await response.json();

        if (data.sucesso) {
            afdAtual = data.afd;
            exibirResultado(data);
            btnSalvar.disabled = false;
        } else {
            mostrarErro('Erro na conversão: ' + data.erro);
        }
    } catch (e) {
        mostrarErro('Erro ao conectar com o servidor: ' + e.message);
    } finally {
        mostrarLoading(false);
    }
}

function exibirResultado(data) {
    // Mostrar seção de resultado
    resultado.style.display = 'block';
    resultado.scrollIntoView({ behavior: 'smooth' });

    // Exibir informações do AFND
    infoAFND.innerHTML = `
        <div class="info-grid">
            <div class="info-item">
                <span class="info-label">Estados:</span>
                <span class="info-value">{${data.afnd.estados.join(', ')}}</span>
            </div>
            <div class="info-item">
                <span class="info-label">Alfabeto:</span>
                <span class="info-value">{${data.afnd.alfabeto.join(', ')}}</span>
            </div>
            <div class="info-item">
                <span class="info-label">Estado inicial:</span>
                <span class="info-value">${data.afnd.estado_inicial}</span>
            </div>
            <div class="info-item">
                <span class="info-label">Estados finais:</span>
                <span class="info-value">{${data.afnd.estados_finais.join(', ')}}</span>
            </div>
            <div class="info-item">
                <span class="info-label">Transições ε:</span>
                <span class="badge ${data.afnd.tem_epsilon ? 'badge-success' : 'badge-info'}">
                    ${data.afnd.tem_epsilon ? 'Sim' : 'Não'}
                </span>
            </div>
        </div>
    `;

    // Exibir informações do AFD
    infoAFD.innerHTML = `
        <div class="info-grid">
            <div class="info-item">
                <span class="info-label">Estados:</span>
                <span class="info-value">{${data.afd.estados.join(', ')}}</span>
            </div>
            <div class="info-item">
                <span class="info-label">Alfabeto:</span>
                <span class="info-value">{${data.afd.alfabeto.join(', ')}}</span>
            </div>
            <div class="info-item">
                <span class="info-label">Estado inicial:</span>
                <span class="info-value">${data.afd.estado_inicial}</span>
            </div>
            <div class="info-item">
                <span class="info-label">Estados finais:</span>
                <span class="info-value">{${data.afd.estados_finais.join(', ')}}</span>
            </div>
            <div class="info-item">
                <span class="info-label">Redução:</span>
                <span class="badge badge-info">
                    ${data.afnd.estados.length} → ${data.afd.estados.length} estados
                </span>
            </div>
        </div>
    `;

    // Exibir tabela de transições
    exibirTabelaTransicoes(data.afd);

    // Limpar resultado de teste anterior
    resultadoTeste.innerHTML = '';
    inputCadeia.value = '';
}

function exibirTabelaTransicoes(afd) {
    let html = '<div class="transition-table"><table><thead><tr>';
    html += '<th>Estado</th>';
    
    // Cabeçalho com símbolos do alfabeto
    for (const simbolo of afd.alfabeto) {
        html += `<th>${simbolo}</th>`;
    }
    html += '</tr></thead><tbody>';

    // Linhas da tabela
    for (const estado of afd.estados) {
        html += '<tr>';
        
        // Nome do estado com marcadores
        let estadoNome = estado;
        if (estado === afd.estado_inicial && afd.estados_finais.includes(estado)) {
            estadoNome = `<span class="estado-inicial estado-final">→* ${estado}</span>`;
        } else if (estado === afd.estado_inicial) {
            estadoNome = `<span class="estado-inicial">→ ${estado}</span>`;
        } else if (afd.estados_finais.includes(estado)) {
            estadoNome = `<span class="estado-final">* ${estado}</span>`;
        }
        html += `<td>${estadoNome}</td>`;

        // Transições
        for (const simbolo of afd.alfabeto) {
            const destino = afd.transicoes[estado]?.[simbolo] || '-';
            html += `<td>${destino}</td>`;
        }
        html += '</tr>';
    }

    html += '</tbody></table></div>';
    html += '<p style="margin-top: 15px; color: var(--text-secondary); font-size: 0.9rem;">';
    html += '<strong>Legenda:</strong> → estado inicial | * estado final</p>';

    tabelaTransicoes.innerHTML = html;
}

async function testarCadeia() {
    if (!afdAtual) {
        alert('Por favor, converta um AFND primeiro');
        return;
    }

    const cadeia = inputCadeia.value;

    try {
        const response = await fetch('/api/testar-cadeia', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                afd: afdAtual,
                cadeia: cadeia
            })
        });

        const data = await response.json();

        if (data.sucesso) {
            exibirResultadoTeste(data);
        } else {
            alert('Erro ao testar cadeia: ' + data.erro);
        }
    } catch (e) {
        alert('Erro ao conectar com o servidor: ' + e.message);
    }
}

function exibirResultadoTeste(data) {
    const classe = data.aceita ? 'aceita' : 'rejeita';
    const emoji = data.aceita ? '✅' : '❌';
    const status = data.aceita ? 'ACEITA' : 'REJEITA';
    
    // Explicação para cadeia vazia
    let explicacao = '';
    if (data.cadeia === 'ε (vazio)' || data.cadeia === '') {
        if (data.aceita) {
            explicacao = '<p style="margin-top: 10px; font-size: 0.9rem;"><em>💡 A cadeia vazia é aceita porque o estado inicial é um estado final.</em></p>';
        } else {
            explicacao = '<p style="margin-top: 10px; font-size: 0.9rem;"><em>💡 A cadeia vazia é rejeitada porque o estado inicial não é um estado final.</em></p>';
        }
    }

    let html = `
        <div class="test-result ${classe}">
            <div class="test-result-header">${emoji} ${status}</div>
            <p><strong>Cadeia:</strong> "${data.cadeia}"</p>
            <p><strong>Caminho:</strong></p>
            <div class="test-path">${data.caminho.join(' → ')}</div>
            ${explicacao}
        </div>
    `;

    resultadoTeste.innerHTML = html;
}

async function carregarExemplos() {
    try {
        const response = await fetch('/api/exemplos');
        const data = await response.json();

        if (data.exemplos && data.exemplos.length > 0) {
            let html = '';
            const descricoes = {
                'exemplo1.json': '❌ Termina com "ab" (rejeita cadeia vazia)',
                'exemplo2.json': '❌ Com transições ε (rejeita cadeia vazia)',
                'exemplo3.json': '❌ Contém "000" (rejeita cadeia vazia)',
                'exemplo4.json': '✅ Linguagem (ab)* (aceita cadeia vazia)',
                'exemplo5.json': '✅ Termina com "a" ou vazia (aceita ε)',
                'exemplo6.json': '✅ Aceita tudo - Σ* (aceita ε)',
                'exemplo7.json': '✅ Linguagem a* com ε (aceita cadeia vazia)'
            };

            for (const exemplo of data.exemplos) {
                const descricao = descricoes[exemplo] || 'Exemplo de AFND';
                const icone = descricao.startsWith('✅') ? '✅' : '❌';
                
                html += `
                    <div class="exemplo-item" onclick="carregarExemplo('${exemplo}')">
                        <h4>${icone} ${exemplo}</h4>
                        <p>${descricao}</p>
                    </div>
                `;
            }
            listaExemplos.innerHTML = html;
        } else {
            listaExemplos.innerHTML = '<p>Nenhum exemplo disponível</p>';
        }
    } catch (e) {
        console.error('Erro ao carregar exemplos:', e);
        listaExemplos.innerHTML = '<p>Erro ao carregar exemplos</p>';
    }
}

async function carregarExemplo(nomeArquivo) {
    try {
        const response = await fetch(`/api/exemplo/${nomeArquivo}`);
        const data = await response.json();

        if (data.sucesso) {
            inputAFND.value = JSON.stringify(data.dados, null, 2);
            modalExemplos.style.display = 'none';
            esconderErro();
        } else {
            alert('Erro ao carregar exemplo: ' + data.erro);
        }
    } catch (e) {
        alert('Erro ao conectar com o servidor: ' + e.message);
    }
}

function abrirModalExemplos() {
    modalExemplos.style.display = 'flex';
}

function limparCampos() {
    inputAFND.value = '';
    esconderErro();
    resultado.style.display = 'none';
    afdAtual = null;
    btnSalvar.disabled = true;
}

function salvarAFD() {
    if (!afdAtual) {
        alert('Nenhum AFD para salvar');
        return;
    }

    const json = JSON.stringify(afdAtual, null, 2);
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'afd_convertido.json';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

function mostrarErro(mensagem) {
    inputError.textContent = mensagem;
    inputError.classList.add('show');
}

function esconderErro() {
    inputError.textContent = '';
    inputError.classList.remove('show');
}

function mostrarLoading(mostrar) {
    if (mostrar) {
        loading.style.display = 'block';
        resultado.style.display = 'none';
    } else {
        loading.style.display = 'none';
    }
}

// Carregar exemplo padrão ao iniciar (opcional)
window.addEventListener('load', () => {
    // Você pode descomentar para carregar um exemplo automaticamente
    // carregarExemplo('exemplo1.json');
});
