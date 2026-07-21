# Local AI & Server Setup | Soberania Digital

Repositório centralizador das configurações de infraestrutura e orquestração do ecossistema local de **Inteligência Artificial Soberana** da D-Oryzon, rodando localmente no servidor de Daniel Germano.

---

## 🛠️ Arquitetura do Sistema

O ecossistema baseia-se na execução local de Large Language Models (LLMs) via **Ollama**, com uma interface de chat integrada via **Open WebUI**, tudo encapsulado em contêineres **Docker**.

```bash
local-ai-setup/
├── docker-compose.yml       # Orquestração do Ollama e Open WebUI
├── setup_webui.ps1          # Script de automação de instalação do WebUI
├── nextcloud_tool.py        # Ferramenta em Python para sincronizar IA com Nextcloud
├── daniel_profile.md        # Perfil de memória técnica e comportamental do Daniel
├── local_ai_optimization.md # Documentação técnica de otimização de RAM/VRAM
└── Modelfile-*              # Arquivos de personalização de agentes Ollama:
    ├── Modelfile-sophia     # Agente assistente com foco filosófico e analítico
    ├── Modelfile-companion  # Agente para controle de rotinas e acompanhamento
    ├── Modelfile-mind       # Agente focado em lógica, psicologia e reflexão
    ├── Modelfile-lang       # Agente para auxílio em tradução e idiomas
    └── Modelfile-tech       # Agente de desenvolvimento, eletrônica e código
```

---

## ⚙️ Principais Arquivos e Funções

1.  **Docker Compose (`docker-compose.yml`):**
    *   Sobe o serviço de IA local garantindo suporte a aceleração gráfica por GPU (NVIDIA Docker Toolkit para a GTX 970), otimizando o tempo de processamento de tokens.
2.  **Ollama Modelfiles (`Modelfile-*`):**
    *   Definem as personalizações de prompt de sistema, temperatura e contexto para criar agentes locais especializados com personalidades distintas e dados específicos de base de conhecimento.
3.  **Ferramenta Nextcloud (`nextcloud_tool.py`):**
    *   Script que integra e sincroniza arquivos de histórico e contexto das IAs de forma automatizada com o armazenamento na nuvem privada Nextcloud do Daniel.

---

## 🚀 Como Inicializar o Servidor de IA

Certifique-se de possuir o Docker e o Docker Compose instalados no sistema.

1. Suba os contêineres em segundo plano:
   ```bash
   docker compose up -d
   ```

2. Acesse a interface web do chat local em `http://localhost:3000` (ou na porta configurada no compose).
