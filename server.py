"""
Servidor Web para o Conversor de Autômatos
Fornece uma interface web para testar o conversor de AFND para AFD
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import os
from urllib.parse import urlparse, parse_qs
from afnd import AFND
from conversor import Conversor


class ConversorHandler(SimpleHTTPRequestHandler):
    """Handler HTTP customizado para servir a interface e processar requisições"""
    
    def do_GET(self):
        """Manipula requisições GET"""
        parsed_path = urlparse(self.path)
        
        # API para listar exemplos
        if parsed_path.path == '/api/exemplos':
            self.send_json_response(self.listar_exemplos())
            return
        
        # API para carregar exemplo específico
        if parsed_path.path.startswith('/api/exemplo/'):
            nome_arquivo = parsed_path.path.split('/')[-1]
            self.send_json_response(self.carregar_exemplo(nome_arquivo))
            return
        
        # Servir arquivos estáticos
        if parsed_path.path == '/' or parsed_path.path == '':
            self.path = '/web/index.html'
        elif parsed_path.path.startswith('/web/'):
            pass  # Manter o caminho
        else:
            self.path = '/web' + self.path
        
        return SimpleHTTPRequestHandler.do_GET(self)
    
    def do_POST(self):
        """Manipula requisições POST"""
        if self.path == '/api/converter':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                dados = json.loads(post_data.decode('utf-8'))
                resultado = self.converter_afnd(dados)
                self.send_json_response(resultado)
            except Exception as e:
                self.send_json_response({'erro': str(e)}, status=400)
            return
        
        if self.path == '/api/testar-cadeia':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                dados = json.loads(post_data.decode('utf-8'))
                resultado = self.testar_cadeia(dados)
                self.send_json_response(resultado)
            except Exception as e:
                self.send_json_response({'erro': str(e)}, status=400)
            return
        
        self.send_error(404)
    
    def listar_exemplos(self):
        """Lista os exemplos disponíveis"""
        pasta_exemplos = 'exemplos'
        exemplos = []
        
        if os.path.exists(pasta_exemplos):
            for arquivo in os.listdir(pasta_exemplos):
                if arquivo.endswith('.json') and not arquivo.endswith('_afd.json'):
                    exemplos.append(arquivo)
        
        return {'exemplos': sorted(exemplos)}
    
    def carregar_exemplo(self, nome_arquivo):
        """Carrega um exemplo específico"""
        caminho = os.path.join('exemplos', nome_arquivo)
        
        if not os.path.exists(caminho):
            return {'erro': 'Exemplo não encontrado'}
        
        try:
            with open(caminho, 'r', encoding='utf-8') as f:
                dados = json.load(f)
            return {'sucesso': True, 'dados': dados}
        except Exception as e:
            return {'erro': str(e)}
    
    def converter_afnd(self, dados_afnd):
        """Converte AFND para AFD"""
        try:
            # Criar AFND
            afnd = AFND.from_json(dados_afnd)
            
            # Converter para AFD
            conversor = Conversor(afnd)
            afd = conversor.converter(verbose=False)
            
            # Preparar resposta
            resposta = {
                'sucesso': True,
                'afnd': {
                    'estados': sorted(list(afnd.estados)),
                    'alfabeto': sorted(list(afnd.alfabeto)),
                    'estado_inicial': afnd.estado_inicial,
                    'estados_finais': sorted(list(afnd.estados_finais)),
                    'transicoes': afnd.transicoes,
                    'tem_epsilon': afnd.tem_epsilon
                },
                'afd': {
                    'estados': sorted(list(afd.estados), key=str),
                    'alfabeto': sorted(list(afd.alfabeto)),
                    'estado_inicial': afd.estado_inicial,
                    'estados_finais': sorted(list(afd.estados_finais), key=str),
                    'transicoes': afd.transicoes
                }
            }
            
            return resposta
        except Exception as e:
            return {'sucesso': False, 'erro': str(e)}
    
    def testar_cadeia(self, dados):
        """Testa uma cadeia no AFD"""
        try:
            from afd import AFD
            
            afd_dados = dados['afd']
            cadeia = dados['cadeia']
            
            # Recriar AFD
            afd = AFD(
                estados=afd_dados['estados'],
                alfabeto=afd_dados['alfabeto'],
                transicoes=afd_dados['transicoes'],
                estado_inicial=afd_dados['estado_inicial'],
                estados_finais=afd_dados['estados_finais']
            )
            
            # Processar cadeia
            aceita, caminho = afd.processar_cadeia(cadeia)
            
            return {
                'sucesso': True,
                'aceita': aceita,
                'caminho': caminho,
                'cadeia': cadeia if cadeia else 'ε (vazio)'
            }
        except Exception as e:
            return {'sucesso': False, 'erro': str(e)}
    
    def send_json_response(self, data, status=200):
        """Envia resposta JSON"""
        self.send_response(status)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))
    
    def log_message(self, format, *args):
        """Log customizado"""
        print(f"[{self.address_string()}] {format % args}")


def iniciar_servidor(porta=8000):
    """Inicia o servidor web"""
    server_address = ('', porta)
    httpd = HTTPServer(server_address, ConversorHandler)
    
    print("╔════════════════════════════════════════════════════════════╗")
    print("║     CONVERSOR DE AUTÔMATOS - INTERFACE WEB                ║")
    print("╚════════════════════════════════════════════════════════════╝")
    print(f"\n🌐 Servidor iniciado em: http://localhost:{porta}")
    print(f"📂 Pasta web: {os.path.abspath('web')}")
    print(f"\n🚀 Acesse no navegador: http://localhost:{porta}")
    print("\n⏹️  Pressione Ctrl+C para parar o servidor\n")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n👋 Servidor encerrado!")
        httpd.server_close()


if __name__ == "__main__":
    # Mudar para o diretório do projeto
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    iniciar_servidor()
