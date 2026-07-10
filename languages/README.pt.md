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
Sincroniza e gerencia a documentação no seu cofre do Obsidian baseado no modelo LLM-Wiki de Karpathy. Se for o primeiro uso, o script solicitará a rota da bóveda.
* **Ingest** (`/memory ingest`): Examina arquivos brutos em `raw/`, cria esboços wiki em `wiki/` e atualiza o índice.
* **Query** (`/memory query "termo"`): Realiza buscas rápidas por palavras-chave em todos os documentos wiki.
* **Lint** (`/memory lint`): Identifica links quebrados ou arquivos órfãos, com opção de auto-correção.

### 📊 `/insights [scope] [timeframe]`
Compila métricas de uso e abre um painel dinâmico no seu navegador padrão.
* **Scope**: `workspace` (padrão, filtra o projeto atual) ou `global` (consolida todos os workspaces).
* **Timeframe**: `all` (padrão, analisa todo o histórico) ou `month` (limita aos últimos 30 dias).

### ⚡ `/compact [nome_da_sessao]`
Extrai o conteúdo do chat atual, escreve um resumo em `raw/Sessions/` no seu cofre do Obsidian e inicia o ingest silencioso.
1. Execute `/compact banco-de-dados`.
2. Em seguida, limpe o terminal com `/clear`.
3. Ao iniciar a nova tela limpa, o assistente lerá a página de sessão no Obsidian para restaurar o estado.

---

## 🤖 Inicialização de Contexto para Assistentes de IA

Se você for um assistente de IA trabalhando em um espaço de trabalho com este repositório:
1. Execute `agy plugin install .` para registrar todas as habilidades.
2. Leia as regras em [GEMINI.md](GEMINI.md) para se alinhar com as diretrizes do projeto.

---

## 📄 Licença

Este projeto está licenciado sob a Licença MIT.
