# 🇮🇹 claudegravity-commands

Un plugin Antigravity avanzato e multipiattaforma che porta comandi essenziali per la configurazione dell'area di lavoro, strumenti diagnostici, sincronizzazione della memoria a lungo termine in Obsidian e analisi del flusso di sviluppo.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white)
![Markdown](https://img.shields.io/badge/-Markdown-000000?logo=markdown&logoColor=white)
![OS](https://img.shields.io/badge/OS-Linux%20%7C%20macOS%20%7C%20Windows-indigo)
![Platform](https://img.shields.io/badge/Platform-Antigravity%20CLI-success)

---

<div align="center">

**Language / Idioma / Langue / Língua / Lingua**

🇺🇸/🇬🇧 [English](../README.md) | 🇨🇷 [Español](README.es.md) | 🇫🇷 [Français](README.fr.md) | 🇵🇹/🇧🇷 [Português](README.pt.md) | 🇮🇹 [**Italiano**](README.it.md)

</div>

---

> [!NOTE]
> Questa repository è interamente multipiattaforma e modulare. Si integra alla perfezione nella tua CLI Antigravity, fornendo comandi personalizzati per automatizzare le decisioni tecniche, gli audit locali e le metriche di prompt.

---

## 💻 Comandi Slash Disponibili

Una volta installato, digitando `/` nella CLI Antigravity verranno mostrati i seguenti comandi nel menu di completamento automatico:

| Comando | Categoria | Scopo | Azione Principale |
|:---|:---|:---|:---|
| `/init` | 🛠️ Configurazione | Inizializzatore Regole | Esegue la scansione del progetto e genera un file `GEMINI.md` personalizzato. |
| `/doctor` | 🩺 Diagnostica | Verifica del Sistema | Controlla credenziali, cartelle di fiducia, file JSON e strumenti richiesti. |
| `/memory`| 🧠 Memoria | Sync Wiki in Obsidian | Collega il tuo vault e sincronizza le note e log di progetto (supporta `ingest`, `query`, `lint`). |
| `/compact` | ⚡ Contesto | Compattatore dei Log | Riassume l'historico della sessione corrente, esporta nel vault e pulisce il contesto. |
| `/insights` | 📊 Analisi | Dashboard di Analisi | Genera un report HTML interattivo con grafici SVG e audit degli errori di terminale. |

---

## 🚀 Installazione e Validazione

Per installare il plugin a livello globale sul tuo sistema Antigravity locale:

### 1. Registrare il Plugin
Clona la repository locale, naviga all'interno della cartella principale ed esegui:
```bash
agy plugin install .
```

### 2. Verificare le Abilità
Conferma che le 5 abilità si siano caricate correttamente nella tua CLI:
```bash
agy plugin list
```

### 3. Convalidare l'Integrità
Controlla gli schemi delle abilità e l'integrità del codice eseguendo:
```bash
agy plugin validate .
```

---

## 🛠️ Specifiche dei Comandi e Parametri

### 📂 `/memory <action> [parameter]`
Sincronizza e gestisce le direttive locali utilizzando il design LLM-Wiki di Karpathy.
- **Specifiche delle Cartelle & Archiviazione**:
  - Configura il percorso del vault in `~/.gemini/antigravity-cli/memory_config.json`.
  - La posizione predefinita/raccomandata del vault è all'interno della cartella documenti personale (ad esempio, `~/Documents/code_brain/` o `~/Documents/ObsidianVault/`).
- **Azioni**:
  - `/memory` (o `/memory workspace`): Sincronizza le regole locali di `GEMINI.md` in una nota di progetto (`wiki/Projects/<nome_del_progetto>.md`) nel vault.
  - `/memory ingest`: Esegue la scansione dei file grezzi in `raw/`, crea bozze nella wiki in `wiki/` e aggiorna l'indice.
  - `/memory query "termine"`: Esegue ricerche rapide per parola chiave in tutte le pagine della wiki.
  - `/memory lint`: Verifica la presenza di collegamenti interrotti e pagine orfane, con auto-correzione dell'indice.

### ⚡ `/compact [nome_della_sessione]`
Estrae i dettagli dal log di conversazione attivo (`transcript.jsonl`), scrive un riassunto strutturato in `raw/Sessions/` del tuo vault Obsidian e avvia la compilazione silenziosa.
1. Esegui `/compact [nome_della_sessione]`.
2. **Fase Manuale `/clear`**: Devi eseguire manualmente la comando integrata `/clear` nella chat per pulire il contesto di memoria attiva. L'assistente non può avviare `/clear` automaticamente poiché la finestra di contesto e il buffer di schermo sono gestiti strettamente dall'applicazione CLI host.
3. All'avvio della sessione pulita, l'agente leggerà il file di sessione in Obsidian per ripristinare lo stato.

### 📊 `/insights [scope] [timeframe]`
Compila statistiche di sviluppo locale e apre una dashboard interattiva nel browser predefinito.
* **Scope**: `workspace` (default, filtra solo il progetto corrente) o `global` (consolida tutti gli workspace).
* **Timeframe**: `all` (default, tutto lo storico) o `month` (limita agli ultimi 30 giorni).

---

## 🤖 Inizializzazione del Contesto per gli Assistenti IA

Se sei un assistente IA che lavora in coppia programmando all'interno di un'area di lavoro contenente questa repository:
1. Esegui `agy plugin install .` per registrare tutte le abilità.
2. Leggi le regole locali in [GEMINI.md](GEMINI.md) per allinearti con le linee guida del progetto.

---

## 📄 Licenza

Questo progetto è rilasciato sotto Licenza MIT.
