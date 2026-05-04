# 🚀 Configuración Local: Proxy de IA (Multi-Server)

Este documento detalla la arquitectura de servicios locales configurada en el Mac Mini para el uso de **Claude Code** sin costos de suscripción, utilizando tanto el bridge de **OpenRouter** como el **Adapter Nativo de Google Gemini**.

---

## 🛠️ Requisitos del Entorno
- **Runtime**: Python 3.14 (vía `uv`)
- **Directorio de Trabajo**: `/Users/.../free-claude-code`
- **Herramientas**: `httpx`, `pydantic-settings`, `uvicorn`

---

## 🏗️ Arquitectura de Servidores

### 1. Servidor Google Gemini (Nativo)
Utiliza el **Adapter Nativo** (`GoogleGeminiProvider`) para saltar las restricciones de protocolo y usar la cuota gratuita de Google AI Studio directamente.

- **Puerto**: `8083`
- **Protocolo**: Google Gemini Nativo (`/v1beta/models/`)
- **Cuota**: ~1,500 peticiones/día (Nivel gratuito)
- **Configuración `.env`**:
  ```bash
  GOOGLE_API_KEY="tu_api_key_aistudio"
  MODEL="google/gemini-2.0-flash"
  HOST="127.0.0.1"
  PORT=8083


### 2. Iniciar manualmente 
```
uv run uvicorn server:app --host 127.0.0.1 --port 8083 --log-level debug
```  

### 3. Iniciar automaticamente

Abre tu archivo de configuracion Zsh 
```
nano ~/.zshrc
```

Pegar , Esto creará un comando llamado free-claude que configura el entorno y lanza la herramienta de una sola vez:
```
# Uso gratuito via Google Gemini Nativo
alias claude-free='export ANTHROPIC_BASE_URL="http://localhost:8083" && export ANTHROPIC_API_KEY="local-token" && claude'

# Uso prepago via OpenRouter
alias claude-paid='export ANTHROPIC_BASE_URL="http://localhost:8082" && export ANTHROPIC_API_KEY="local-token" && claude'
```

Guarda y aplica los cambios

- Presiona `Ctrl + O`, luego `Enter` para guardar.
- Presiona `Ctrl + X` para salir.
- Aplica los cambios con: `source ~/.zshrc`


### 4. Como Trabajar

1. **En la primera pestaña:** Inicia el proxy (dentro de la carpeta del proyecto `free-claude-code`):  ```uv run server.py```
2. **En la segunda pestaña:** Ve a cualquier proyecto y simplemente escribe: 
    ```claude-free``` o `claude-paid`