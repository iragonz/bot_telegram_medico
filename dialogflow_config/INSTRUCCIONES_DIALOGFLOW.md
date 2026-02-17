# Instrucciones para Configurar Dialogflow ES

## Paso 1: Crear Cuenta y Proyecto en Google Cloud

1. Ve a https://console.cloud.google.com/
2. Crea un nuevo proyecto llamado `asistente-medico-virtual`
3. Activa la API de Dialogflow:
   - En el menú, busca "APIs y servicios"
   - Click en "Habilitar APIs y servicios"
   - Busca "Dialogflow API"
   - Click en "Habilitar"

## Paso 2: Crear Service Account

1. En Google Cloud Console, ve a "IAM y administración" → "Cuentas de servicio"
2. Click en "Crear cuenta de servicio"
3. Nombre: `dialogflow-webhook-sa`
4. Rol: `Dialogflow API Admin`
5. Click en "Crear clave" → JSON
6. Descarga el archivo JSON y guárdalo como:
   ```
   dialogflow_config/service-account-key.json
   ```
7. **IMPORTANTE:** Añade este archivo a `.gitignore` (ya está incluido)

## Paso 3: Configurar Variables de Entorno

Copia `.env.example` a `.env` y completa:

```bash
# Google Cloud / Dialogflow
GOOGLE_APPLICATION_CREDENTIALS=dialogflow_config/service-account-key.json
DIALOGFLOW_PROJECT_ID=asistente-medico-virtual
DIALOGFLOW_LANGUAGE_CODE=es

# Gemini API
GEMINI_API_KEY=tu_gemini_api_key

# Telegram
TELEGRAM_BOT_TOKEN=tu_telegram_bot_token

# Configuración RAG
TOP_K_RESULTS=3
SIMILARITY_THRESHOLD=0.7
```

## Paso 4: Crear Agente en Dialogflow ES

### Opción A: Crear manualmente (recomendado para aprender)

1. Ve a https://dialogflow.cloud.google.com/
2. Click en "Create Agent"
3. Configuración:
   - **Agent name:** AsistenteMedicoVirtual
   - **Default language:** Spanish - es
   - **Default time zone:** Europe/Madrid
   - **Google Project:** Selecciona tu proyecto creado

4. Sigue las instrucciones en `intents_setup.md` para crear todas las intenciones y entidades

### Opción B: Importar agente pre-configurado (más rápido)

Si tienes un archivo ZIP exportado:

1. En Dialogflow Console, click en el ícono de ⚙️ (Settings)
2. Tab "Export and Import"
3. "IMPORT FROM ZIP"
4. Selecciona el archivo `dialogflow_config/AsistenteMedicoVirtual.zip` (si existe)
5. Escribe "IMPORT" para confirmar
6. El agente se importará con todas las configuraciones

## Paso 5: Configurar Webhook en Dialogflow

1. En Dialogflow Console, ve a "Fulfillment" en el menú lateral
2. Habilita "Webhook"
3. URL: Por ahora deja `https://example.com/webhook` (lo cambiaremos después)
4. Click "Save"

## Paso 6: Exponer Webhook con ngrok

Para que Dialogflow pueda comunicarse con tu webhook local:

1. Instala ngrok: https://ngrok.com/download
2. En una terminal, ejecuta:
   ```bash
   ngrok http 5000
   ```
3. Copia la URL HTTPS que aparece (ej: `https://abc123.ngrok.io`)
4. Ve a Dialogflow → Fulfillment
5. Actualiza la URL del webhook a: `https://abc123.ngrok.io/webhook`
6. Guarda los cambios

## Paso 7: Crear Bot de Telegram

1. Abre Telegram y busca [@BotFather](https://t.me/botfather)
2. Envía el comando: `/newbot`
3. Sigue las instrucciones:
   - **Nombre del bot:** Asistente Médico Virtual
   - **Username:** asistente_medico_bot (o el que prefieras, debe terminar en `bot`)
4. Copia el **token** que te da BotFather
5. Pégalo en `.env` como `TELEGRAM_BOT_TOKEN`

## Paso 8: Obtener API Key de Gemini

1. Ve a https://aistudio.google.com/app/apikey
2. Click en "Get API Key"
3. Crea una API key para tu proyecto
4. Copia la key y pégala en `.env` como `GEMINI_API_KEY`

## Paso 9: Verificar Instalación

Ejecuta el script de verificación:

```bash
cd "E:\Practica IA Clásica\asistente-medico"
python src/verify_setup.py
```

Este script verificará:
- ✅ Variables de entorno configuradas
- ✅ Credenciales de Dialogflow válidas
- ✅ Conexión con Gemini
- ✅ Token de Telegram válido
- ✅ Base de datos vectorial creada

## Paso 10: Integración Telegram ↔ Dialogflow (Opcional)

Si quieres usar la integración nativa de Dialogflow con Telegram:

1. En Dialogflow Console, ve a "Integrations"
2. Click en "Telegram"
3. Pega tu **Telegram Bot Token**
4. Click "Start"

**NOTA:** Nuestra implementación usa un bot Python personalizado que soporta voz, así que esta integración es opcional.

## Paso 11: Testing

### Test de Dialogflow
1. En Dialogflow Console, usa el panel de la derecha
2. Prueba frases como:
   - "Hola"
   - "¿Qué es el paracetamol?"
   - "¿Cuál es la dosis de ibuprofeno?"

### Test del Webhook
1. Inicia el servidor webhook:
   ```bash
   python src/webhook_server.py
   ```
2. En otra terminal con ngrok activo
3. Prueba en Dialogflow Console
4. Verifica logs en el terminal del webhook

### Test del Bot de Telegram
1. Inicia el bot:
   ```bash
   python src/telegram_bot.py
   ```
2. Abre Telegram y busca tu bot
3. Envía `/start`
4. Prueba con texto y notas de voz

## Troubleshooting

### Error: "GOOGLE_APPLICATION_CREDENTIALS not found"
- Verifica que el archivo `service-account-key.json` existe
- Verifica que la ruta en `.env` es correcta

### Error: "Dialogflow authentication failed"
- Verifica que habilitaste la Dialogflow API en Google Cloud
- Verifica que la service account tiene los permisos correctos

### Error: "Webhook timeout"
- Verifica que ngrok está ejecutándose
- Verifica que el webhook server está activo
- Verifica que la URL en Dialogflow Fulfillment es correcta

### Error: "Telegram bot not responding"
- Verifica que el token es correcto
- Verifica que el bot está iniciado (`telegram_bot.py`)
- Revisa los logs en `logs/telegram_bot.log`

### Error: "Gemini API error"
- Verifica que la API key es válida
- Verifica que tienes cuota disponible en Google AI Studio

## Recursos Adicionales

- [Documentación Dialogflow ES](https://cloud.google.com/dialogflow/es/docs)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Gemini API Documentation](https://ai.google.dev/docs)
- [Whisper GitHub](https://github.com/openai/whisper)
