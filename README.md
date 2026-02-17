# 🏥 Asistente Médico Virtual - Sistema Conversacional por Voz

Sistema completo de IA conversacional para asistencia médica básica, implementando un pipeline end-to-end con capacidades de voz, RAG (Retrieval-Augmented Generation), y múltiples integraciones.

## 📋 Descripción del Proyecto

Asistente virtual médico que permite a usuarios consultar información sobre medicamentos, síntomas, primeros auxilios y tratamientos básicos a través de **voz y texto**. El sistema utiliza:

- **Dialogflow ES** para procesamiento de lenguaje natural
- **Gemini 2.5 Flash** para generación de respuestas
- **ChromaDB** para búsqueda semántica en base de conocimiento
- **Whisper** para Speech-to-Text
- **pyttsx3** para Text-to-Speech
- **Telegram Bot** como interfaz principal

## 🎯 Caso de Uso

**Público objetivo:** Personas que buscan información médica básica antes de consultar a un profesional.

**Funcionalidades:**
- Consulta de dosis y administración de medicamentos comunes
- Información sobre efectos secundarios e interacciones
- Guía de primeros auxilios básicos
- Orientación sobre síntomas comunes
- Interacción por voz o texto en Telegram

**Valor añadido:** Acceso rápido 24/7 a información médica confiable desde la base de conocimiento.

## 🏗️ Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────────┐
│                         USUARIO                                  │
│                    (Telegram / Voz / Texto)                      │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    TELEGRAM BOT                                  │
│              (python-telegram-bot)                               │
│  ┌──────────────┐              ┌──────────────┐                 │
│  │   Whisper    │              │   pyttsx3    │                 │
│  │    (STT)     │              │    (TTS)     │                 │
│  └──────────────┘              └──────────────┘                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DIALOGFLOW ES                                 │
│                  (NLU + Intent Matching)                         │
│                                                                   │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Intents: 12+ intenciones                               │   │
│  │  Entities: medicamento, síntoma, situación (+ Regex)    │   │
│  │  Contexts: gestión de estado conversacional             │   │
│  └─────────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    WEBHOOK SERVER                                │
│                     (Flask API)                                  │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    RAG PIPELINE                                  │
│                                                                   │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  1. RETRIEVAL                                            │  │
│  │     - Query Embedding (sentence-transformers)            │  │
│  │     - Semantic Search en ChromaDB                        │  │
│  │     - Top-K documentos relevantes                        │  │
│  └──────────────────────────────────────────────────────────┘  │
│                         │                                        │
│                         ▼                                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  2. AUGMENTATION                                         │  │
│  │     - Construcción de contexto                           │  │
│  │     - Validación de relevancia                           │  │
│  └──────────────────────────────────────────────────────────┘  │
│                         │                                        │
│                         ▼                                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  3. GENERATION                                           │  │
│  │     - Prompt Engineering                                 │  │
│  │     - Gemini 2.5 Flash LLM                               │  │
│  │     - Respuesta contextualizada                          │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                 BASE DE CONOCIMIENTO                             │
│                                                                   │
│  ┌──────────────────┐         ┌───────────────────────────┐    │
│  │  DOCUMENTOS      │         │      CHROMADB             │    │
│  │  (PDF/Imágenes)  │ ──OCR─> │   (Vector Database)       │    │
│  │                  │         │                           │    │
│  │ - Prospectos     │ Tesse-  │ - Embeddings              │    │
│  │ - Guías médicas  │ract +   │ - Búsqueda semántica      │    │
│  │ - Documentos     │ Regex   │ - Metadatos               │    │
│  └──────────────────┘         └───────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
```

## 📁 Estructura del Proyecto

```
asistente-medico/
│
├── src/                              # Código fuente
│   ├── ocr_processor.py              # Procesamiento OCR de documentos
│   ├── vector_db_ingestion.py        # Ingesta a ChromaDB
│   ├── rag_pipeline.py               # Pipeline RAG completo
│   ├── voice_services.py             # STT/TTS con Whisper y pyttsx3
│   ├── webhook_server.py             # Servidor Flask para Dialogflow
│   └── telegram_bot.py               # Bot de Telegram con voz
│
├── dialogflow_config/                # Configuración Dialogflow
│   ├── intents_setup.md              # Documentación de intents
│   ├── INSTRUCCIONES_DIALOGFLOW.md   # Guía de configuración
│   └── service-account-key.json      # Credenciales (NO en git)
│
├── documents/                        # Documentos fuente (input)
├── processed_documents/              # Documentos procesados (output OCR)
├── chroma_db/                        # Base de datos vectorial
├── audio_files/                      # Archivos de audio temporales
├── logs/                             # Logs del sistema
│
├── requirements.txt                  # Dependencias Python
├── .env.example                      # Template de variables de entorno
├── .env                              # Variables de entorno (NO en git)
├── .gitignore                        # Archivos ignorados por Git
└── README.md                         # Este archivo
```

## 🚀 Instalación y Configuración

### 1. Prerrequisitos

- Python 3.9+
- Tesseract OCR instalado
- ffmpeg (para procesamiento de audio)
- Cuenta de Google Cloud (para Dialogflow)
- API Key de Gemini
- Bot de Telegram creado

### 2. Instalar Dependencias del Sistema

**Windows:**
```bash
# Instalar Tesseract OCR
# Descargar de: https://github.com/UB-Mannheim/tesseract/wiki
# Añadir al PATH: C:\Program Files\Tesseract-OCR

# Instalar ffmpeg
# Descargar de: https://ffmpeg.org/download.html
```

**Linux/Mac:**
```bash
# Tesseract
sudo apt-get install tesseract-ocr tesseract-ocr-spa

# ffmpeg
sudo apt-get install ffmpeg
```

### 3. Clonar e Instalar Dependencias Python

```bash
cd "E:\Practica IA Clásica\asistente-medico"

# Crear entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Instalar dependencias
pip install -r requirements.txt
```

### 4. Configurar Variables de Entorno

```bash
# Copiar template
cp .env.example .env

# Editar .env con tus credenciales
```

Variables necesarias en `.env`:
```bash
# Gemini API
GEMINI_API_KEY=tu_gemini_api_key

# Telegram
TELEGRAM_BOT_TOKEN=tu_telegram_bot_token

# Dialogflow (opcional si usas solo RAG)
GOOGLE_APPLICATION_CREDENTIALS=dialogflow_config/service-account-key.json
DIALOGFLOW_PROJECT_ID=tu_project_id
DIALOGFLOW_LANGUAGE_CODE=es

# Configuración
TOP_K_RESULTS=3
SIMILARITY_THRESHOLD=0.7
WEBHOOK_PORT=5000
```

### 5. Configurar Dialogflow ES

Sigue las instrucciones detalladas en:
```
dialogflow_config/INSTRUCCIONES_DIALOGFLOW.md
```

Pasos resumidos:
1. Crear proyecto en Google Cloud
2. Habilitar Dialogflow API
3. Crear Service Account y descargar credenciales
4. Crear agente en Dialogflow Console
5. Configurar intents, entities, contexts (ver `intents_setup.md`)
6. Habilitar webhook y configurar URL

### 6. Crear Bot de Telegram

```bash
# En Telegram, busca @BotFather
# Ejecuta: /newbot
# Sigue instrucciones y copia el token
# Pégalo en .env como TELEGRAM_BOT_TOKEN
```

### 7. Obtener API Key de Gemini

1. Ve a https://aistudio.google.com/app/apikey
2. Crea API key
3. Cópiala en `.env` como `GEMINI_API_KEY`

## 📊 Pipeline de Datos (Proceso Offline)

### Paso 1: Añadir Documentos

Coloca documentos médicos en la carpeta `documents/`:
```bash
documents/
├── paracetamol_prospecto.pdf
├── ibuprofeno_ficha.pdf
├── primeros_auxilios_guia.pdf
└── medicamentos_comunes.png
```

### Paso 2: Procesar con OCR

```bash
python src/ocr_processor.py
```

Esto:
- ✅ Extrae texto de PDFs e imágenes con Tesseract
- ✅ Limpia y normaliza el texto
- ✅ Extrae entidades con Regex (medicamentos, dosis, etc.)
- ✅ Guarda resultados en `processed_documents/`

### Paso 3: Ingestar a Base de Datos Vectorial

```bash
python src/vector_db_ingestion.py
```

Esto:
- ✅ Crea embeddings con sentence-transformers
- ✅ Divide textos en chunks con overlap
- ✅ Almacena en ChromaDB con metadata
- ✅ Prepara para búsqueda semántica

## 🎮 Uso del Sistema

### Opción 1: Bot de Telegram (Recomendado)

```bash
# Iniciar bot
python src/telegram_bot.py
```

**Funcionalidades:**
- ✅ Enviar mensajes de texto
- ✅ Enviar notas de voz (transcripción automática)
- ✅ Recibir respuestas en texto y voz
- ✅ Comandos: `/start`, `/help`, `/info`

### Opción 2: Webhook para Dialogflow

```bash
# Terminal 1: Iniciar webhook
python src/webhook_server.py

# Terminal 2: Exponer con ngrok
ngrok http 5000
# Copiar URL HTTPS y configurar en Dialogflow Fulfillment
```

**Endpoints:**
- `POST /webhook` - Webhook de Dialogflow
- `GET /health` - Health check
- `POST /test-rag` - Test directo del RAG

### Opción 3: Prueba Directa del RAG

```bash
python src/rag_pipeline.py
```

Ejecuta queries de prueba y muestra resultados del pipeline RAG.

## 🧪 Testing

### Test de Componentes Individuales

```bash
# Test OCR
python src/ocr_processor.py

# Test Vector DB
python src/vector_db_ingestion.py

# Test RAG
python src/rag_pipeline.py

# Test Voice Services
python src/voice_services.py
```

### Test Integrado

1. **Test de texto en Telegram:**
   - Envía: "¿Cuál es la dosis de paracetamol?"
   - Verifica respuesta contextualizada

2. **Test de voz en Telegram:**
   - Envía nota de voz: "Información sobre ibuprofeno"
   - Verifica transcripción y respuesta en voz

3. **Test de Dialogflow Console:**
   - Ve a https://dialogflow.cloud.google.com/
   - Usa el panel de prueba a la derecha
   - Prueba diferentes intents

## 📝 Ejemplos de Uso

### Consultas de Texto

```
Usuario: "Hola"
Bot: ¡Hola! 👋 Soy tu asistente médico virtual...

Usuario: "¿Qué es el paracetamol?"
Bot: [Consulta RAG + Gemini] El paracetamol es un analgésico...

Usuario: "¿Cuál es la dosis para adultos?"
Bot: [Usa contexto] La dosis recomendada para adultos es...
```

### Consultas de Voz

```
Usuario: [🎤 Nota de voz] "Efectos secundarios del ibuprofeno"
Bot: 📝 Escuché: Efectos secundarios del ibuprofeno
Bot: [Texto] Los principales efectos secundarios del ibuprofeno son...
Bot: [🔊 Audio] [Respuesta sintetizada en voz]
```

## 🔧 Troubleshooting

### Error: "Tesseract not found"
```bash
# Windows: Añadir a PATH
# Linux: sudo apt-get install tesseract-ocr
```

### Error: "No module named 'google.cloud'"
```bash
pip install google-cloud-dialogflow
```

### Error: "ChromaDB connection failed"
```bash
# Verificar que el directorio chroma_db/ existe
# Resetear: python src/vector_db_ingestion.py
```

### Error: "Gemini API quota exceeded"
```bash
# Verificar cuota en https://aistudio.google.com/
# Reducir número de queries
```

### Bot de Telegram no responde
```bash
# Verificar token en .env
# Verificar que el bot está iniciado
# Revisar logs/telegram_bot.log
```

## 📊 Métricas y Evaluación

### Cobertura de Funcionalidades

| Requisito | Estado | Detalles |
|-----------|--------|----------|
| 10+ Intenciones | ✅ | 12 intenciones + Welcome + Fallback |
| Entidades personalizadas | ✅ | medicamento, síntoma, situación |
| Entidades Regex | ✅ | código postal, teléfono, email |
| Gestión de contexto | ✅ | Contextos para multi-turno |
| Follow-up intents | ✅ | Conversaciones continuas |
| Integración mensajería | ✅ | Telegram con respuestas multimedia |
| STT | ✅ | Whisper (open source) |
| TTS | ✅ | pyttsx3 (open source) |
| OCR | ✅ | Tesseract con Regex |
| Base vectorial | ✅ | ChromaDB |
| RAG | ✅ | Retrieval + Gemini 2.5 Flash |
| Webhook | ✅ | Flask con respuestas dinámicas |

### Calidad de Respuestas

- **Precisión**: Respuestas basadas en documentos reales
- **Relevancia**: Top-K con threshold de similitud
- **Seguridad**: No alucinaciones, indica cuando no sabe
- **Latencia**: < 3 segundos para respuestas típicas

## 🎓 Conceptos Técnicos Implementados

### 1. NLU con Dialogflow ES
- Intent classification
- Entity extraction (system + custom + regex)
- Context management
- Follow-up intents
- Multi-turn conversations

### 2. RAG (Retrieval-Augmented Generation)
- Document ingestion con OCR
- Text chunking con overlap
- Semantic embeddings
- Vector similarity search
- Context-aware generation

### 3. Voice Interface
- Speech-to-Text con Whisper
- Text-to-Speech con pyttsx3
- Audio format handling
- Voice activity detection

### 4. Integración Multi-canal
- Telegram Bot API
- Webhook server con Flask
- Asynchronous message handling
- Multimedia responses (texto + voz)

## 📖 Referencias y Documentación

- [Dialogflow ES Documentation](https://cloud.google.com/dialogflow/es/docs)
- [Gemini API Docs](https://ai.google.dev/docs)
- [Whisper OpenAI](https://github.com/openai/whisper)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [python-telegram-bot](https://python-telegram-bot.org/)

## ⚠️ Limitaciones y Disclaimers

1. **No sustituye consulta médica**: Este sistema es solo informativo
2. **Conocimiento limitado**: Solo sabe lo que está en los documentos
3. **No para emergencias**: Llamar al 112 en caso de emergencia real
4. **Precisión OCR**: Depende de calidad de documentos
5. **Costos API**: Gemini tiene cuotas y puede tener costos

## 🚀 Mejoras Futuras

- [ ] Interfaz web con React
- [ ] Soporte multi-idioma
- [ ] Base de datos SQL para historial
- [ ] Analytics y dashboard
- [ ] Fine-tuning de embeddings
- [ ] Integración con WhatsApp
- [ ] Voice cloning para TTS más natural
- [ ] OCR avanzado con Azure Document Intelligence

## 👥 Autor

**Proyecto de Evaluación Final**
- Asignatura: Herramientas de IA Clásica
- Máster en IA, Cloud Computing y DevOps
- Instructor: Renbin Chen

## 📄 Licencia

Proyecto educativo - Uso académico

---

**⚕️ Recuerda:** Este es un sistema educativo. Para consultas médicas reales, consulta siempre a un profesional de la salud.
