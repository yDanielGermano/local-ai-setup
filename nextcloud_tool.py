"""
title: D-Oryzon Nextcloud WebDAV Integration Tool
author: D-Oryzon
author_url: https://github.com/d-oryzon
version: 1.0
description: Permite que a IA local liste, leia e visualize arquivos dentro do Nextcloud de Daniel Germano usando WebDAV de forma 100% local e segura.
"""

import os
import requests
import xml.etree.ElementTree as ET
from typing import Dict, Any, List

class Tools:
    def __init__(self):
        # As 'valves' são as configurações editáveis diretamente na interface da Open WebUI
        self.valves = {
            "NEXTCLOUD_URL": "http://100.64.53.33",  # IP do Servidor
            "NEXTCLOUD_USER": "ydanielgermano",      # Usuário padrão
            "NEXTCLOUD_PASSWORD": "",                # Requer senha de aplicativo do Nextcloud
        }

    def list_files(self, folder_path: str = "/") -> str:
        """
        Lista todos os arquivos e diretórios contidos em uma pasta do seu Nextcloud.
        :param folder_path: O caminho da pasta a ser listada (ex: '/' para a raiz, '/Documentos' ou '/Fotos').
        """
        url = self.valves["NEXTCLOUD_URL"]
        user = self.valves["NEXTCLOUD_USER"]
        password = self.valves["NEXTCLOUD_PASSWORD"]

        if not password:
            return "Erro: A senha de aplicativo do Nextcloud não foi configurada nas Valves da Tool."

        # Garante a formatação do caminho
        folder_path = folder_path.strip()
        if not folder_path.startswith("/"):
            folder_path = "/" + folder_path
        
        # Endpoint WebDAV do Nextcloud
        webdav_url = f"{url}/remote.php/dav/files/{user}{folder_path}"
        
        headers = {
            "Depth": "1"  # Retorna apenas a pasta e seus filhos diretos
        }

        try:
            response = requests.request(
                "PROPFIND",
                webdav_url,
                auth=(user, password),
                headers=headers,
                timeout=10
            )
            
            if response.status_code not in [207, 301]:
                return f"Erro ao acessar o Nextcloud: HTTP {response.status_code} - {response.reason}"
            
            # Parsing do XML de resposta do WebDAV
            root = ET.fromstring(response.content)
            
            # Namespace padrão do WebDAV
            ns = {"d": "DAV:"}
            
            items = []
            for resp in root.findall("d:response", ns):
                href = resp.find("d:href", ns).text
                # Decodifica caminhos URL para formato amigável
                decoded_href = requests.utils.unquote(href)
                
                # Pega apenas o nome do arquivo ou pasta
                name = decoded_href.rstrip("/").split("/")[-1]
                if not name or name == user:
                    continue  # Pula o próprio diretório pai
                
                propstat = resp.find("d:propstat", ns)
                if propstat is not None:
                    prop = propstat.find("d:prop", ns)
                    if prop is not None:
                        resourcetype = prop.find("d:resourcetype", ns)
                        is_dir = resourcetype is not None and resourcetype.find("d:collection", ns) is not None
                        type_str = "Pasta" if is_dir else "Arquivo"
                        
                        getcontentlength = prop.find("d:getcontentlength", ns)
                        size = getcontentlength.text if getcontentlength is not None else "0"
                        size_kb = round(int(size) / 1024, 2) if size != "0" else 0
                        
                        items.append(f"- [{type_str}] {name} ({size_kb} KB)" if not is_dir else f"- [{type_str}] {name}/")

            if not items:
                return f"A pasta '{folder_path}' está vazia ou não pôde ser listada."
                
            return f"Arquivos na pasta '{folder_path}' do Nextcloud:\n" + "\n".join(items)

        except Exception as e:
            return f"Erro de conexão com o Nextcloud: {e}"

    def read_file(self, file_path: str) -> str:
        """
        Lê e extrai o conteúdo de texto de um arquivo de texto (.txt, .md, .py, .json) do seu Nextcloud.
        :param file_path: O caminho completo do arquivo a ser lido (ex: '/Documentos/anotacoes.md').
        """
        url = self.valves["NEXTCLOUD_URL"]
        user = self.valves["NEXTCLOUD_USER"]
        password = self.valves["NEXTCLOUD_PASSWORD"]

        if not password:
            return "Erro: A senha de aplicativo do Nextcloud não foi configurada."

        file_path = file_path.strip()
        if not file_path.startswith("/"):
            file_path = "/" + file_path

        webdav_url = f"{url}/remote.php/dav/files/{user}{file_path}"

        try:
            response = requests.get(
                webdav_url,
                auth=(user, password),
                timeout=15
            )
            
            if response.status_code == 200:
                # Limita a leitura a 15000 caracteres para evitar estourar o contexto da IA local
                content = response.text
                if len(content) > 15000:
                    return f"Conteúdo do arquivo {file_path} (Truncado para evitar estouro de memória):\n\n" + content[:15000] + "\n\n...[Arquivo muito longo, truncado pela IA]..."
                return f"Conteúdo do arquivo {file_path}:\n\n" + content
            else:
                return f"Erro ao ler arquivo: HTTP {response.status_code} - {response.reason}. Certifique-se de que o arquivo existe e o caminho está correto."
        except Exception as e:
            return f"Erro ao tentar ler o arquivo no Nextcloud: {e}"
