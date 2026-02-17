# 🚀 Quick Start Guide - Asistente Médico Virtual

Guía rápida para poner en marcha el proyecto en 15 minutos.

## ⚡ Setup Rápido (Configuración Mínima)

### 1. Instalar Dependencias del Sistema

**Windows:**
```bash
# Descargar e instalar Tesseract OCR
# https://github.com/UB-Mannheim/tesseract/wiki
# Añadir al PATH: C:\Program Files\Tesseract-OCR

# Descargar e instalar ffmpeg (opcional para audio)
# https://ffmpeg.org/download.html
```

**Linux/Mac:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr tesseract-ocr-spa ffmpeg python3-dev
```

### 2. Instalar Dependencias de Python

```bash
cd "E:\Practica IA Clásica\asistente-medico"

# Crear entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Instalar paquetes
pip install -r requirements.txt
```

**Nota:** La instalación puede tardar 5-10 minutos (descarga de modelos).

### 3. Configurar Variables de Entorno

```bash
# Copiar template
copy .env.example .env  # Windows
# cp .env.example .env  # Linux/Mac

# Editar .env con tus credenciales
notepad .env  # Windows
# nano .env  # Linux
```

**Variables ESENCIALES:**
```bash
# Gemini API (OBLIGATORIO)
GEMINI_API_KEY=tu_api_key_de_gemini

# Telegram Bot (OBLIGATORIO)
TELEGRAM_BOT_TOKEN=tu_token_de_telegram

# Dialogflow (OPCIONAL - puede funcionar sin esto)
DIALOGFLOW_PROJECT_ID=tu_project_id
GOOGLE_APPLICATION_CREDENTIALS=dialogflow_config/service-account-key.json
```

### 4. Obtener API Keys

#### A. Gemini API Key (2 minutos)
1. Ve a https://aistudio.google.com/app/apikey
2. Click "Get API key" → "Create API key"
3. Copia y pega en `.env` como `GEMINI_API_KEY`

#### B. Telegram Bot Token (3 minutos)
1. Abre Telegram y busca `@BotFather`
2. Envía: `/newbot`
3. Nombre: `Asistente Médico Virtual`
4. Username: `asistente_medico_bot` (o similar, debe terminar en `bot`)
5. Copia el token y pega en `.env` como `TELEGRAM_BOT_TOKEN`

### 5. Verificar Instalación

```bash
python src/verify_setup.py
```

Deberías ver:
```
✓ Python Version
✓ Variables de Entorno
✓ Estructura de Directorios
✓ Dependencias de Python
✓ Gemini API
✓ Telegram Bot
```

## 🎯 Opción 1: Testing Básico (Sin Dialogflow)

### Paso 1: Añadir Documentos de Prueba

```bash
# Ya hay un documento de muestra incluido
# documents/muestra_paracetamol.txt

# Opcionalmente, añade tus propios PDFs médicos
```

### Paso 2: Procesar Documentos

```bash
# Procesar con OCR
python src/ocr_processor.py

# Ingestar a base de datos vectorial
python src/vector_db_ingestion.py
```

Salida esperada:
```
✓ Procesado exitosamente: muestra_paracetamol.txt
✓ Documento 'muestra_paracetamol.txt' ingested: 3 chunks
Total en colección: 3 chunks
```

### Paso 3: Probar RAG Pipeline

```bash
python src/rag_pipeline.py
```

Verás queries de prueba ejecutándose con respuestas generadas.

### Paso 4: Iniciar Bot de Telegram

```bash
python src/telegram_bot.py
```

Salida esperada:
```
🤖 Bot de Telegram iniciado
Dialogflow: ✗ (usando RAG directo)
Voice Interface: ✓
RAG Pipeline: ✓
El bot está escuchando...
```

### Paso 5: Probar en Telegram

1. Abre Telegram
2. Busca tu bot por username (ej: `@asistente_medico_bot`)
3. Envía `/start`
4. Prueba preguntas:
   - "¿Cuál es la dosis de paracetamol?"
   - "¿Para qué sirve el paracetamol?"
   - 🎤 Envía una nota de voz: "Efectos secundarios del paracetamol"

**¡Listo! El sistema está funcionando en modo básico (sin Dialogflow).**

---

## 🎯 Opción 2: Setup Completo (Con Dialogflow)

Si quieres la experiencia completa con NLU avanzado:

### Paso 1: Configurar Google Cloud y Dialogflow

Sigue las instrucciones detalladas en:
```
dialogflow_config/INSTRUCCIONES_DIALOGFLOW.md
```

Resumen:
1. Crear proyecto en Google Cloud
2. Habilitar Dialogflow API
3. Crear Service Account → Descargar JSON
4. Crear agente en Dialogflow Console
5. Configurar intents y entities (ver `intents_setup.md`)

### Paso 2: Configurar Webhook

```bash
# Terminal 1: Iniciar webhook server
python src/webhook_server.py

# Terminal 2: Exponer con ngrok
ngrok http 5000
```

Copiar URL de ngrok (ej: `https://abc123.ngrok.io`) y configurar en Dialogflow:
- Ir a Fulfillment → Webhook
- URL: `https://abc123.ngrok.io/webhook`
- Save

### Paso 3: Iniciar Bot con Dialogflow

```bash
python src/telegram_bot.py
```

Ahora verás:
```
🤖 Bot de Telegram iniciado
Dialogflow: ✓  ← Ahora está activo
Voice Interface: ✓
RAG Pipeline: ✓
```

---

## 🧪 Testing Rápido

### Test 1: Texto Simple
```
Tú: "Hola"
Bot: "¡Hola! 👋 Soy tu asistente médico virtual..."

Tú: "¿Qué es el paracetamol?"
Bot: [Respuesta contextualizada desde documentos]
```

### Test 2: Voz
```
🎤 [Nota de voz]: "Dosis de paracetamol"
Bot: "📝 Escuché: Dosis de paracetamol"
Bot: [Respuesta en texto]
Bot: 🔊 [Respuesta en audio]
```

### Test 3: Sin Información
```
Tú: "¿Qué opinas de la homeopatía?"
Bot: "No tengo información suficiente en mi base de conocimiento..."
```

---

## 📊 Arquitectura Simplificada

```
Usuario (Telegram)
    ↓
Telegram Bot (Python)
    ↓
[Opcional] Dialogflow ES → Webhook Flask
    ↓
RAG Pipeline:
  1. Buscar en ChromaDB (embeddings)
  2. Recuperar documentos relevantes
  3. Generar respuesta con Gemini 2.5 Flash
    ↓
Respuesta al Usuario (texto + voz)
```

---

## ⚠️ Troubleshooting Rápido

### Error: "Tesseract not found"
```bash
# Windows: Añadir a PATH
# Verificar con: tesseract --version
```

### Error: "GEMINI_API_KEY not found"
```bash
# Verificar que .env existe y tiene la key correcta
cat .env | grep GEMINI  # Linux/Mac
type .env | findstr GEMINI  # Windows
```

### Bot no responde en Telegram
```bash
# Verificar que el token es correcto
# Verificar que el script está ejecutándose
# Revisar logs/telegram_bot.log
```

### "No module named X"
```bash
pip install -r requirements.txt
```

### Error de memoria con Whisper
```bash
# Usar modelo más pequeño
# En voice_services.py cambiar:
# model_size="base" → model_size="tiny"
```

---

## 📝 Próximos Pasos

Una vez que el sistema básico funciona:

1. **Añadir más documentos:**
   - Colocar PDFs médicos en `documents/`
   - Re-ejecutar OCR e ingesta

2. **Configurar Dialogflow:**
   - Para mejor NLU y gestión de contextos
   - Seguir `INSTRUCCIONES_DIALOGFLOW.md`

3. **Personalizar:**
   - Modificar prompts en `rag_pipeline.py`
   - Ajustar parámetros de similitud
   - Añadir más intenciones en Dialogflow

4. **Producción:**
   - Usar servidor web real (Gunicorn)
   - Configurar dominio permanente (no ngrok)
   - Añadir monitoring y logs

---

## 🎓 Documentación Completa

- **README.md** - Documentación técnica completa
- **INFORME_PROYECTO.md** - Informe académico detallado
- **ARQUITECTURA_DIAGRAMA.txt** - Diagrama de arquitectura
- **dialogflow_config/** - Configuración de Dialogflow

---

## 🆘 Ayuda

Si encuentras problemas:

1. Revisa los logs en `logs/`
2. Ejecuta `python src/verify_setup.py`
3. Consulta el README.md completo
4. Verifica las variables de entorno en `.env`

---

**¡Disfruta tu asistente médico virtual!** 🏥🤖
