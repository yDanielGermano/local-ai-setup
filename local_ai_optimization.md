# Manual de Otimização e Recursos das IAs Locais (D-Oryzon)

Este manual contém as orientações práticas para extrair a máxima velocidade do seu ecossistema de IA local e instalar os plugins gratuitos diretamente no painel do **Open WebUI** (`http://100.64.53.33:3000`).

---

## 1. Otimização Crítica de Desempenho (GTX 970 - Windows)

Para evitar travamentos de tela ou delays (que ativam gatilhos de ansiedade), você precisa configurar o **Ollama** no seu Windows (servidor) para rodar de forma ultra-focada, garantindo que ele use apenas a VRAM rápida e não tente carregar múltiplos modelos de uma vez.

### Passos de Otimização no Windows:
1. Abra o **Menu Iniciar** e pesquise por **"Editar as variáveis de ambiente do sistema"**.
2. Clique no botão **"Variáveis de Ambiente..."** na parte inferior.
3. Em **"Variáveis do Sistema"** (parte inferior), clique em **"Novo..."** e adicione as seguintes variáveis:
   * **`OLLAMA_MAX_LOADED_MODELS`** = `1`  
     *(Garante que apenas 1 modelo fique carregado na VRAM por vez. Evita que o Ollama tente espremer dois modelos na GTX 970 de 4GB, o que jogaria as IAs para a CPU lenta).*
   * **`OLLAMA_NUM_PARALLEL`** = `1`  
     *(Garante que a GPU processe uma requisição por vez, usando 100% do poder de processamento da GTX 970 para te dar respostas instantâneas de 30-50+ tokens/segundo).*
4. Reinicie o aplicativo do **Ollama** no seu Windows (feche no System Tray e abra novamente) para aplicar.

---

## 2. Busca na Web Autónoma (Gratuito e Open Source)

Para ensinar suas IAs a buscarem informações confiáveis em tempo real e de forma 100% autónoma na internet:

1. Acesse o **Open WebUI** no navegador (`http://100.64.53.33:3000`) com seu usuário administrador.
2. Vá em **Admin Settings** (Configurações de Administrador) -> **Web Search**.
3. Ative a chave **Enable Web Search**.
4. No campo **Web Search Engine**, selecione **duckduckgo** (ou **google_pse** se tiver a chave do Google).
5. Salve as configurações.
6. A partir de agora, qualquer chat nas personas locais terá o ícone de "globo" para buscar e extrair conteúdos de sites em tempo real de forma automática.

---

## 3. Instalação da Tool Nextcloud (WebDAV Local)

Criei um código de ferramenta personalizado em Python para que suas IAs locais possam interagir com seu Nextcloud local de forma segura e rápida.

### Passos para Instalação:
1. Abra o arquivo **[nextcloud_tool.py](file:///home/ydanielgermano/Documentos/Projetos/local-ai-setup/nextcloud_tool.py)** no seu editor e copie todo o seu código.
2. Acesse o painel da Open WebUI -> **Workspace** -> **Tools** (Ferramentas).
3. Clique em **"Create Tool"** (+ ou Criar Ferramenta) no canto superior direito.
4. Dê o nome de **`Nextcloud Integration`** e cole o código completo no editor de texto.
5. Salve a Ferramenta.
6. Em **Valves** (na engrenagem de configuração da tool criada), preencha o seu usuário do Nextcloud (`ydanielgermano`) e crie uma **Senha de Aplicativo** nas configurações de segurança do seu Nextcloud, inserindo-a no campo correspondente (não use sua senha mestra por questões de segurança).
7. Salve e ative a Tool nos seus modelos de chat. A IA agora poderá ler seus arquivos com comandos simples como: *"liste meus arquivos do Nextcloud na pasta raiz"* ou *"leia o arquivo /anotacoes.txt no Nextcloud"*.

---

## 4. Melhores Plugins da Comunidade Open WebUI (1 Clique)

Você pode instalar ferramentas incríveis da comunidade do Open WebUI diretamente colando os links abaixo no painel em **Workspace** -> **Tools** -> **Import Tool** ou **Workspace** -> **Functions** -> **Import Function**:

* **Python Sandbox/Code Interpreter (Executor de Código Local)**:
  * Permite que as IAs locais escrevam e executem códigos em Python localmente para fazer cálculos ou gráficos exatos.
  * Link para importação: `https://openwebui.com/t/openwebui/code_interpreter`
* **URL Scraper / Link Reader (Leitor de Links)**:
  * Permite que você mande qualquer link de site no chat e a IA faça a raspagem do conteúdo completo do texto para debater com você.
  * Link para importação: `https://openwebui.com/t/openwebui/web_scraper`

---

## 5. Como Uploadar e Sincronizar o seu Perfil Pessoal (RAG)

Para garantir que a IA local tenha acesso a todos os detalhes do seu histórico acadêmico, carreira e neurodivergência que estruturamos no arquivo de perfil:

1. Acesse a Open WebUI -> **Workspace** -> **Documents** (Documentos).
2. Clique em **"Upload Document"** e selecione o arquivo **[daniel_profile.md](file:///home/ydanielgermano/Documentos/Projetos/local-ai-setup/daniel_profile.md)** que está na pasta do seu computador.
3. Adicione a tag `#daniel_profile` ao documento.
4. Pronto! O Open WebUI processará o arquivo e ele servirá como fonte de RAG automática para todas as conversas locais.
5. Além disso, as principais memórias já foram injetadas **nativamente nos System Prompts** das personas `mindspace-advisor`, `oryzon-tech-senior` e `oryzon-companion` no Ollama.
