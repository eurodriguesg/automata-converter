"""
Programa principal para converter AFND em AFD
"""

import json
import sys
import os
from afnd import AFND
from conversor import Conversor


def carregar_afnd_de_arquivo(caminho_arquivo):
    """
    Carrega um AFND a partir de um arquivo JSON
    
    Args:
        caminho_arquivo: Caminho para o arquivo JSON
        
    Returns:
        Instância de AFND ou None se houver erro
    """
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
        
        # Validar estrutura do JSON
        campos_obrigatorios = ['estados', 'alfabeto', 'transicoes', 'estado_inicial', 'estados_finais']
        for campo in campos_obrigatorios:
            if campo not in dados:
                print(f"Erro: Campo obrigatório '{campo}' não encontrado no arquivo JSON")
                return None
        
        return AFND.from_json(dados)
    
    except FileNotFoundError:
        print(f"Erro: Arquivo '{caminho_arquivo}' não encontrado")
        return None
    except json.JSONDecodeError as e:
        print(f"Erro ao decodificar JSON: {e}")
        return None
    except Exception as e:
        print(f"Erro ao carregar AFND: {e}")
        return None


def salvar_afd_em_arquivo(afd, caminho_arquivo):
    """
    Salva um AFD em um arquivo JSON
    
    Args:
        afd: Instância de AFD
        caminho_arquivo: Caminho para salvar o arquivo JSON
    """
    try:
        with open(caminho_arquivo, 'w', encoding='utf-8') as arquivo:
            json.dump(afd.to_json(), arquivo, indent=2, ensure_ascii=False)
        print(f"\nAFD salvo em: {caminho_arquivo}")
    except Exception as e:
        print(f"Erro ao salvar AFD: {e}")


def testar_cadeias(afd):
    """
    Permite ao usuário testar cadeias no AFD gerado
    
    Args:
        afd: Instância de AFD
    """
    print("\n" + "="*60)
    print("TESTE DE CADEIAS")
    print("="*60)
    print("Digite 'sair' para encerrar os testes\n")
    
    while True:
        cadeia = input("Digite uma cadeia para testar (ou 'sair'): ").strip()
        
        if cadeia.lower() == 'sair':
            break
        
        if cadeia == '':
            cadeia = 'ε'
            print("Testando cadeia vazia (ε)")
            aceita, caminho = afd.processar_cadeia('')
        else:
            aceita, caminho = afd.processar_cadeia(cadeia)
        
        print(f"Cadeia: {cadeia}")
        print(f"Caminho: {' → '.join(caminho)}")
        print(f"Resultado: {'ACEITA' if aceita else 'REJEITA'}")
        print()


def exibir_menu():
    """Exibe o menu de opções"""
    print("\n" + "="*60)
    print("CONVERSOR DE AUTÔMATOS - AFND PARA AFD")
    print("="*60)
    print("1. Converter arquivo JSON")
    print("2. Carregar exemplo e converter")
    print("3. Sair")
    print("="*60)


def main():
    """Função principal"""
    print("╔════════════════════════════════════════════════════════════╗")
    print("║        CONVERSOR DE AUTÔMATOS - AFND PARA AFD             ║")
    print("╚════════════════════════════════════════════════════════════╝")
    
    # Se um arquivo foi passado como argumento
    if len(sys.argv) > 1:
        caminho_arquivo = sys.argv[1]
        
        if not os.path.exists(caminho_arquivo):
            print(f"\nErro: Arquivo '{caminho_arquivo}' não encontrado")
            return
        
        print(f"\nCarregando AFND de: {caminho_arquivo}")
        afnd = carregar_afnd_de_arquivo(caminho_arquivo)
        
        if afnd is None:
            return
        
        print("\n" + str(afnd))
        
        # Converter
        conversor = Conversor(afnd)
        afd = conversor.converter(verbose=True)
        
        print("\n" + str(afd))
        afd.exibir_tabela_transicao()
        
        # Perguntar se deseja salvar
        resposta = input("\nDeseja salvar o AFD em arquivo? (s/n): ").strip().lower()
        if resposta == 's':
            nome_saida = caminho_arquivo.replace('.json', '_afd.json')
            salvar_afd_em_arquivo(afd, nome_saida)
        
        # Perguntar se deseja testar cadeias
        resposta = input("\nDeseja testar cadeias no AFD? (s/n): ").strip().lower()
        if resposta == 's':
            testar_cadeias(afd)
    
    else:
        # Modo interativo
        while True:
            exibir_menu()
            opcao = input("\nEscolha uma opção: ").strip()
            
            if opcao == '1':
                caminho = input("Digite o caminho do arquivo JSON: ").strip()
                
                afnd = carregar_afnd_de_arquivo(caminho)
                if afnd is None:
                    continue
                
                print("\n" + str(afnd))
                
                conversor = Conversor(afnd)
                afd = conversor.converter(verbose=True)
                
                print("\n" + str(afd))
                afd.exibir_tabela_transicao()
                
                # Salvar
                resposta = input("\nDeseja salvar o AFD em arquivo? (s/n): ").strip().lower()
                if resposta == 's':
                    nome_saida = caminho.replace('.json', '_afd.json')
                    salvar_afd_em_arquivo(afd, nome_saida)
                
                # Testar cadeias
                resposta = input("\nDeseja testar cadeias no AFD? (s/n): ").strip().lower()
                if resposta == 's':
                    testar_cadeias(afd)
            
            elif opcao == '2':
                # Listar exemplos disponíveis
                pasta_exemplos = 'exemplos'
                if os.path.exists(pasta_exemplos):
                    arquivos = [f for f in os.listdir(pasta_exemplos) if f.endswith('.json')]
                    
                    if arquivos:
                        print("\nExemplos disponíveis:")
                        for i, arquivo in enumerate(arquivos, 1):
                            print(f"{i}. {arquivo}")
                        
                        escolha = input("\nEscolha um exemplo (número): ").strip()
                        try:
                            idx = int(escolha) - 1
                            if 0 <= idx < len(arquivos):
                                caminho = os.path.join(pasta_exemplos, arquivos[idx])
                                
                                afnd = carregar_afnd_de_arquivo(caminho)
                                if afnd is None:
                                    continue
                                
                                print("\n" + str(afnd))
                                
                                conversor = Conversor(afnd)
                                afd = conversor.converter(verbose=True)
                                
                                print("\n" + str(afd))
                                afd.exibir_tabela_transicao()
                                
                                # Testar cadeias
                                resposta = input("\nDeseja testar cadeias no AFD? (s/n): ").strip().lower()
                                if resposta == 's':
                                    testar_cadeias(afd)
                            else:
                                print("Opção inválida")
                        except ValueError:
                            print("Entrada inválida")
                    else:
                        print("\nNenhum exemplo encontrado na pasta 'exemplos'")
                else:
                    print("\nPasta 'exemplos' não encontrada")
            
            elif opcao == '3':
                print("\nEncerrando programa...")
                break
            
            else:
                print("\nOpção inválida! Tente novamente.")


if __name__ == "__main__":
    main()
