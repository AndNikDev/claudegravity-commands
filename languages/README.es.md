# 🇨🇷 claudegravity-commands

Un plugin avanzado y multiplataforma para Antigravity que porta comandos esenciales para configuración de espacios de trabajo, herramientas de diagnóstico, sincronización de memoria a largo plazo en Obsidian y analíticas del flujo de desarrollo.

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python](https://img.shields.io/badge/-Python-3776AB?logo=python&logoColor=white)
![Markdown](https://img.shields.io/badge/-Markdown-000000?logo=markdown&logoColor=white)
![OS](https://img.shields.io/badge/OS-Linux%20%7C%20macOS%20%7C%20Windows-indigo)
![Platform](https://img.shields.io/badge/Platform-Antigravity%20CLI-success)

---

<div align="center">

**Language / Idioma / Langue / Língua / Lingua**

🇺🇸/🇬🇧 [English](../README.md) | 🇨🇷 [**Español**](README.es.md) | 🇫🇷 [Français](README.fr.md) | 🇵🇹/🇧🇷 [Português](README.pt.md) | 🇮🇹 [Italiano](README.it.md)

</div>

---

> [!NOTE]
> Este repositorio es completamente multiplataforma y modular. Se integra a la perfección en tu CLI de Antigravity, proporcionando comandos personalizados para automatizar el registro de decisiones técnicas, auditorías locales y estadísticas de uso de tokens.

---

## 💻 Comandos de Barra Inclinada Disponibles

Una vez instalado, al escribir `/` en la terminal de Antigravity se mostrarán los siguientes comandos en el menú desplegable de autocompletado:

| Comando | Categoría | Propósito | Acción Principal |
|:---|:---|:---|:---|
| `/init` | 🛠️ Configuración | Inicializador de Reglas | Escanea el proyecto actual y genera un archivo `GEMINI.md` de directrices adaptadas. |
| `/doctor` | 🩺 Diagnósticos | Auditoría del Sistema | Comprueba credenciales, directorios de confianza, formatos JSON y herramientas requeridas. |
| `/memory`| 🧠 Memoria | Sincronización en Obsidian | Gestiona la bóveda y sincroniza tus notas de proyecto y wiki (admite `ingest`, `query`, `lint`). |
| `/compact` | ⚡ Contexto | Compresor de Historial | Resume la sesión de chat activa, la exporta a tu bóveda Obsidian y limpia el contexto. |
| `/insights` | 📊 Analíticas | Panel de Desarrollo | Genera un reporte interactivo en HTML con gráficos SVG y analíticas de fricción de terminal. |

---

## 🚀 Instalación y Validación

Para instalar el plugin de forma global en tu sistema local de Antigravity:

### 1. Registrar el Plugin
Clona o descarga este repositorio, entra en la carpeta desde tu terminal y ejecuta:
```bash
agy plugin install .
```

### 2. Verificar Habilidades
Confirma que los 5 comandos de barra inclinada se hayan cargado correctamente en tu CLI:
```bash
agy plugin list
```

### 3. Validar la Integridad
Valida los esquemas de configuración y la estructura interna del plugin corriendo:
```bash
agy plugin validate .
```

---

## 🛠️ Especificaciones de Comandos y Parámetros

### 📂 `/memory <action> [parameter]`
Sincroniza y gestiona las directrices locales utilizando el diseño LLM-Wiki de Karpathy.
- **Especificaciones de Carpetas y Almacenamiento**:
  - Configura la ruta de la bóveda en `~/.gemini/antigravity-cli/memory_config.json`.
  - La ubicación recomendada de la bóveda es dentro de tu directorio de documentos personales (por ejemplo, `~/Documents/code_brain/` o `~/Documents/ObsidianVault/`).
- **Acciones**:
  - `/memory` (o `/memory workspace`): Sincroniza las reglas de tu `GEMINI.md` local como una nota de proyecto (`wiki/Projects/<nombre_del_proyecto>.md`) en la bóveda.
  - `/memory ingest`: Examina archivos crudos en `raw/`, crea borradores ordenados en `wiki/` y los enlaza en el índice.
  - `/memory query "término"`: Realiza búsquedas rápidas por palabras clave en todos tus documentos wiki.
  - `/memory lint`: Identifica páginas huérfanas o enlaces rotos y ofrece corregir el índice de forma automática.

### ⚡ `/compact [nombre_de_sesion]`
Recupera el historial reciente de chat (`transcript.jsonl`), escribe un resumen estructurado en `raw/Sessions/` dentro de tu bóveda Obsidian e inicia la ingesta silenciosa.
1. Ejecuta `/compact [nombre_de_sesion]`.
2. **Paso Manual `/clear`**: Debes ejecutar de forma manual el comando `/clear` en la ventana del chat para limpiar el contexto activo. El asistente no puede ejecutar `/clear` automáticamente debido a limitaciones del cliente terminal, ya que el buffer de pantalla y la sesión de contexto son controlados estrictamente por la aplicación CLI padre.
3. Al iniciar la terminal limpia, el asistente leerá automáticamente el archivo de sesión para restaurar el contexto del trabajo sin ocupar tokens.

### 📊 `/insights [scope] [timeframe]`
Compila métricas de uso de herramientas locales y abre un panel interactivo visual en el navegador.
* **Scope**: `workspace` (defecto, filtra solo el proyecto actual) o `global` (consolida todos los workspaces en el historial).
* **Timeframe**: `all` (defecto, analiza todo el historial acumulado) o `month` (limita el análisis a los últimos 30 días).

---

## 🤖 Inicialización de Contexto para Asistentes de IA

Si eres un asistente de IA emparejado programando dentro de un espacio de trabajo con este repositorio:
1. Corre `agy plugin install .` para registrar todas las habilidades.
2. Lee las reglas en [GEMINI.md](GEMINI.md) para alinearte con las directrices de este proyecto.

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.
