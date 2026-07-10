# 🇵🇹/🇧🇷 claudegravity-commands

Um plugin avançado e multiplataforma para Antigravity que porta comandos essenciais de configuração de espaço de trabalho, ferramentas de diagnóstico, sincronização de memória de longo prazo no Obsidian e análises de fluxo de desenvolvimento.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white)
![Markdown](https://img.shields.io/badge/-Markdown-000000?logo=markdown&logoColor=white)
![OS](https://img.shields.io/badge/OS-Linux%20%7C%20macOS%20%7C%20Windows-indigo)
![Platform](https://img.shields.io/badge/Platform-Antigravity%20CLI-success)

---

<div align="center">

**Language / Idioma / Langue / Língua / Lingua**

🇺🇸/🇬🇧 [English](../README.md) | 🇨🇷 [Español](README.es.md) | 🇫🇷 [Français](README.fr.md) | 🇵🇹/🇧🇷 [**Português**](README.pt.md) | 🇮🇹 [Italiano](README.it.md)

</div>

---

> [!NOTE]
> Este repositório é totalmente multiplataforma e modular. Ele se integra perfeitamente ao seu sistema de CLI do Antigravity, fornecendo comandos personalizados para automatizar registros de decisões técnicas, auditorias locais e monitoramento de prompts.

---

## 💻 Comandos Slash Disponíveis

Uma vez instalado, digitar `/` na CLI do Antigravity exibirá as seguintes opções no menu autocompletar:

| Comando | Categoria | Objetivo | Ação Principal |
|:---|:---|:---|:---|
| `/init` | 🛠️ Configuração | Inicializador de Regras | Verifica o projeto atual e gera um arquivo `GEMINI.md` de regras adaptadas. |
| `/doctor` | 🩺 Diagnósticos | Auditoria de Sistema | Verifica credenciais, diretórios de confiança, formatos JSON e ferramentas requeridas. |
| `/memory`| 🧠 Memória | Sync Wiki no Obsidian | Vincula seu cofre e sincroniza suas notas de projeto (suporta `ingest`, `query`, `lint`). |
| `/compact` | ⚡ Contexto | Compactador de Logs | Resume o histórico de chat ativo, exporta para o Obsidian e limpa o contexto. |
| `/insights` | 📊 Análises | Painel de Insights | Gera um relatório interativo em HTML com gráficos SVG e auditorias de erros. |

---

## 🚀 Instalação e Validação

Para instalar o plugin globalmente no seu sistema local do Antigravity:

### 1. Registrar o Plugin
Clone o repositório localmente, acesse o diretório raiz pelo terminal e execute:
```bash
agy plugin install .
```

### 2. Verificar Habilidades
Confirme se os 5 comandos de barra inclinada carregaram corretamente:
```bash
agy plugin list
```

### 3. Validar a Integridade
Valide os esquemas e a estrutura interna das habilidades executando:
```bash
agy plugin validate .
```

---

## 🛠️ Especificações de Comandos e Parâmetros

### 📂 `/memory <action> [parameter]`
Sincroniza e gerencia as diretrizes locais utilizando o padrão LLM-Wiki de Karpathy.
- **Especificações de Pastas e Armazenamento**:
  - Configura o caminho do cofre em `~/.gemini/antigravity-cli/memory_config.json`.
  - A localização recomendada do cofre é dentro do seu diretório de documentos pessoais (por exemplo, `~/Documents/code_brain/` ou `~/Documents/ObsidianVault/`).
- **Ações**:
  - `/memory` (ou `/memory workspace`): Sincroniza as regras do seu `GEMINI.md` local como uma nota de projeto (`wiki/Projects/<nome_do_projeto>.md`) no cofre.
  - `/memory ingest`: Examina arquivos brutos em `raw/`, cria esboços wiki em `wiki/` e os vincula no índice.
  - `/memory query "termo"`: Realiza buscas rápidas por palavras-chave em todos os documentos wiki.
  - `/memory lint`: Identifica links quebrados ou arquivos órfãos, com opção de auto-correção do índice.

### ⚡ `/compact [nome_da_sessao]`
Extrai o conteúdo do log de conversação ativo (`transcript.jsonl`), grava um resumo estruturado sob `raw/Sessions/` no seu cofre do Obsidian e inicia o ingest silencioso.
1. Execute `/compact [nome_da_sessao]`.
2. **Passo Manual `/clear`**: Você deve executar manualmente o comando integrado `/clear` na janela de chat para limpar o contexto de memória ativa. O assistente não pode acionar `/clear` de forma automática porque o buffer de tela e a sessão de contexto são estritamente gerenciados pelo aplicativo CLI hospedeiro.
3. Ao iniciar a nova tela limpa, o assistente lerá a página de sessão no Obsidian para restaurar o estado.

### 📊 `/insights [scope] [timeframe]`
Compila métricas de uso e abre um painel dinâmico no seu navegador padrão.
* **Scope**: `workspace` (padrão, filtra o projeto atual) ou `global` (consolida todos os workspaces).
* **Timeframe**: `all` (padrão, analisa todo o histórico) ou `month` (limita aos últimos 30 dias).

---

## 🤖 Inicialização de Contexto para Assistentes de IA

Se você for um assistente de IA trabalhando em um espaço de trabalho com este repositório:
1. Execute `agy plugin install .` para registrar todas as habilidades.
2. Leia as regras em [GEMINI.md](GEMINI.md) para se alinhar com as diretrizes do projeto.

---

## 📄 Licença

Este projeto está licenciado sob a Licença MIT.
