"""
Testes unitários para o conversor de autômatos
Execute com: python test_conversor.py
"""

import json
import sys
from afnd import AFND
from afd import AFD
from conversor import Conversor


def teste_epsilon_fecho():
    """Testa a função de ε-fecho"""
    print("\n=== Teste 1: ε-fecho ===")
    
    # AFND com transições épsilon
    dados = {
        "estados": ["q0", "q1", "q2"],
        "alfabeto": ["a"],
        "estado_inicial": "q0",
        "estados_finais": ["q2"],
        "transicoes": {
            "q0": {
                "ε": ["q1"]
            },
            "q1": {
                "ε": ["q2"]
            },
            "q2": {}
        }
    }
    
    afnd = AFND.from_json(dados)
    fecho = afnd.epsilon_fecho("q0")
    
    esperado = {"q0", "q1", "q2"}
    if fecho == esperado:
        print("✅ PASSOU: ε-fecho(q0) = {q0, q1, q2}")
        return True
    else:
        print(f"❌ FALHOU: Esperado {esperado}, obtido {fecho}")
        return False


def teste_mover():
    """Testa a função MOVER"""
    print("\n=== Teste 2: Função MOVER ===")
    
    dados = {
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
    
    afnd = AFND.from_json(dados)
    
    # Teste 1: MOVER({q0}, a) = {q0, q1}
    resultado1 = afnd.mover({"q0"}, "a")
    esperado1 = {"q0", "q1"}
    
    # Teste 2: MOVER({q0, q1}, b) = {q0, q2}
    resultado2 = afnd.mover({"q0", "q1"}, "b")
    esperado2 = {"q0", "q2"}
    
    sucesso = True
    if resultado1 == esperado1:
        print("✅ PASSOU: MOVER({q0}, a) = {q0, q1}")
    else:
        print(f"❌ FALHOU: Esperado {esperado1}, obtido {resultado1}")
        sucesso = False
    
    if resultado2 == esperado2:
        print("✅ PASSOU: MOVER({q0, q1}, b) = {q0, q2}")
    else:
        print(f"❌ FALHOU: Esperado {esperado2}, obtido {resultado2}")
        sucesso = False
    
    return sucesso


def teste_conversao_simples():
    """Testa conversão de AFND simples para AFD"""
    print("\n=== Teste 3: Conversão Simples ===")
    
    # AFND que aceita cadeias terminando com "ab"
    dados = {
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
    
    afnd = AFND.from_json(dados)
    conversor = Conversor(afnd)
    afd = conversor.converter(verbose=False)
    
    # Testar cadeias
    testes = [
        ("ab", True),      # deve aceitar
        ("aab", True),     # deve aceitar
        ("bab", True),     # deve aceitar
        ("a", False),      # deve rejeitar
        ("b", False),      # deve rejeitar
        ("ba", False),     # deve rejeitar
    ]
    
    sucesso = True
    for cadeia, esperado in testes:
        aceita, _ = afd.processar_cadeia(cadeia)
        if aceita == esperado:
            print(f"✅ PASSOU: '{cadeia}' → {'ACEITA' if aceita else 'REJEITA'}")
        else:
            print(f"❌ FALHOU: '{cadeia}' → Esperado {'ACEITA' if esperado else 'REJEITA'}, obtido {'ACEITA' if aceita else 'REJEITA'}")
            sucesso = False
    
    return sucesso


def teste_conversao_com_epsilon():
    """Testa conversão de AFND com transições épsilon"""
    print("\n=== Teste 4: Conversão com ε-transições ===")
    
    dados = {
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
            "q2": {
                "a": ["q2"],
                "b": ["q2"]
            }
        }
    }
    
    afnd = AFND.from_json(dados)
    conversor = Conversor(afnd)
    afd = conversor.converter(verbose=False)
    
    # Testar cadeias
    testes = [
        ("b", True),       # ε para q1, depois b para q2
        ("ab", True),      # a em q0, ε para q1, b para q2
        ("ba", True),      # ε para q1, b para q2, a em q2
        ("a", False),      # fica em q0/q1, não chega em q2
        ("aa", False),     # fica em q0/q1
    ]
    
    sucesso = True
    for cadeia, esperado in testes:
        aceita, _ = afd.processar_cadeia(cadeia)
        if aceita == esperado:
            print(f"✅ PASSOU: '{cadeia}' → {'ACEITA' if aceita else 'REJEITA'}")
        else:
            print(f"❌ FALHOU: '{cadeia}' → Esperado {'ACEITA' if esperado else 'REJEITA'}, obtido {'ACEITA' if aceita else 'REJEITA'}")
            sucesso = False
    
    return sucesso


def teste_arquivo_exemplo():
    """Testa carregamento dos arquivos de exemplo"""
    print("\n=== Teste 5: Arquivos de Exemplo ===")
    
    arquivos = [
        "exemplos/exemplo1.json",
        "exemplos/exemplo2.json",
        "exemplos/exemplo3.json"
    ]
    
    sucesso = True
    for arquivo in arquivos:
        try:
            with open(arquivo, 'r', encoding='utf-8') as f:
                dados = json.load(f)
            
            afnd = AFND.from_json(dados)
            conversor = Conversor(afnd)
            afd = conversor.converter(verbose=False)
            
            print(f"✅ PASSOU: {arquivo} convertido com sucesso")
            print(f"   AFND: {len(afnd.estados)} estados → AFD: {len(afd.estados)} estados")
        except Exception as e:
            print(f"❌ FALHOU: {arquivo} - {e}")
            sucesso = False
    
    return sucesso


def teste_afd_deterministico():
    """Verifica se o AFD resultante é realmente determinístico"""
    print("\n=== Teste 6: Verificação de Determinismo ===")
    
    dados = {
        "estados": ["q0", "q1"],
        "alfabeto": ["a", "b"],
        "estado_inicial": "q0",
        "estados_finais": ["q1"],
        "transicoes": {
            "q0": {
                "a": ["q0", "q1"],
                "b": ["q0"]
            },
            "q1": {}
        }
    }
    
    afnd = AFND.from_json(dados)
    conversor = Conversor(afnd)
    afd = conversor.converter(verbose=False)
    
    # Verificar se cada (estado, símbolo) tem exatamente uma transição
    sucesso = True
    for estado in afd.estados:
        if estado not in afd.transicoes:
            continue
        
        for simbolo in afd.alfabeto:
            if simbolo not in afd.transicoes[estado]:
                print(f"❌ FALHOU: Transição ({estado}, {simbolo}) não definida")
                sucesso = False
                continue
            
            destino = afd.transicoes[estado][simbolo]
            if isinstance(destino, list):
                print(f"❌ FALHOU: Transição ({estado}, {simbolo}) tem múltiplos destinos")
                sucesso = False
    
    if sucesso:
        print("✅ PASSOU: AFD é determinístico (uma transição por (estado, símbolo))")
    
    return sucesso


def executar_todos_testes():
    """Executa todos os testes"""
    print("╔════════════════════════════════════════════════════════════╗")
    print("║            SUITE DE TESTES - CONVERSOR DE AUTÔMATOS       ║")
    print("╚════════════════════════════════════════════════════════════╝")
    
    testes = [
        teste_epsilon_fecho,
        teste_mover,
        teste_conversao_simples,
        teste_conversao_com_epsilon,
        teste_arquivo_exemplo,
        teste_afd_deterministico
    ]
    
    resultados = []
    for teste in testes:
        try:
            resultado = teste()
            resultados.append(resultado)
        except Exception as e:
            print(f"\n❌ ERRO no teste {teste.__name__}: {e}")
            resultados.append(False)
    
    # Resumo
    print("\n" + "="*60)
    print("RESUMO DOS TESTES")
    print("="*60)
    
    passou = sum(resultados)
    total = len(resultados)
    
    print(f"Testes executados: {total}")
    print(f"Testes aprovados: {passou}")
    print(f"Testes reprovados: {total - passou}")
    print(f"Taxa de sucesso: {passou/total*100:.1f}%")
    
    if passou == total:
        print("\n🎉 TODOS OS TESTES PASSARAM! 🎉")
        return 0
    else:
        print(f"\n⚠️  {total - passou} teste(s) falharam")
        return 1


if __name__ == "__main__":
    sys.exit(executar_todos_testes())
