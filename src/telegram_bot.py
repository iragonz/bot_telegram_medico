"""
Telegram Bot con interfaz de voz
Integra Dialogflow, RAG, STT y TTS para asistencia médica conversacional
"""

import os
import logging
import asyncio
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

from telegram import Update, Voice
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

try:
    from google.cloud import dialogflow_v2 as dialogflow
except ImportError:
    dialogflow = None

from voice_services import VoiceInterface
from rag_pipeline import RAGPipeline

# Cargar variables de entorno
load_dotenv()

# Configurar logging (con encoding utf-8 para Windows)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/telegram_bot.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class MedicalAssistantBot:
    """Bot de Telegram con asistencia médica por voz"""

    def __init__(self):
        """Inicializa el bot con todos los servicios necesarios"""
        logger.info("=== Inicializando Medical Assistant Bot ===")

        # Telegram token
        self.token = os.getenv('TELEGRAM_BOT_TOKEN')
        if not self.token:
            raise ValueError("TELEGRAM_BOT_TOKEN no configurado en .env")

        # Dialogflow credentials
        self.project_id = os.getenv('DIALOGFLOW_PROJECT_ID')
        self.session_client = None

        if dialogflow is None:
            logger.warning("google-cloud-dialogflow no instalado, usando RAG directo")
        elif self.project_id and self.project_id != 'tu_project_id_aqui':
            credentials_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')
            if credentials_path and os.path.exists(credentials_path):
                try:
                    self.session_client = dialogflow.SessionsClient()
                    logger.info("Dialogflow client inicializado")
                except Exception as e:
                    logger.warning(f"Error inicializando Dialogflow: {e}, usando RAG directo")
            else:
                logger.warning("Dialogflow credentials no encontradas, usando RAG directo")
        else:
            logger.warning("DIALOGFLOW_PROJECT_ID no configurado, usando RAG directo")

        # Inicializar Voice Services
        self.voice_interface = VoiceInterface(whisper_model="base", tts_rate=150)

        # Inicializar RAG Pipeline (fallback si Dialogflow no está disponible)
        self.rag_pipeline = RAGPipeline(
            top_k=int(os.getenv('TOP_K_RESULTS', 5)),
            similarity_threshold=float(os.getenv('SIMILARITY_THRESHOLD', 0.3))
        )

        # Directorio para archivos de audio
        self.audio_dir = Path("audio_files")
        self.audio_dir.mkdir(exist_ok=True)

        logger.info("Bot inicializado correctamente")

    def get_dialogflow_response(self, text: str, session_id: str) -> str:
        """Obtiene respuesta de Dialogflow"""
        try:
            if not self.session_client or not self.project_id:
                # Fallback a RAG directo
                logger.info("Usando RAG directo (Dialogflow no disponible)")
                rag_result = self.rag_pipeline.query(text)
                return rag_result['response']

            # Crear sesión de Dialogflow
            session = self.session_client.session_path(self.project_id, session_id)

            # Crear query de texto
            text_input = dialogflow.TextInput(
                text=text,
                language_code=os.getenv('DIALOGFLOW_LANGUAGE_CODE', 'es')
            )
            query_input = dialogflow.QueryInput(text=text_input)

            # Enviar query a Dialogflow
            response = self.session_client.detect_intent(
                request={"session": session, "query_input": query_input}
            )

            # Obtener respuesta
            fulfillment_text = response.query_result.fulfillment_text

            logger.info(f"Dialogflow response: {fulfillment_text[:100]}...")

            return fulfillment_text

        except Exception as e:
            logger.error(f"Error en Dialogflow: {str(e)}")
            # Fallback a RAG
            rag_result = self.rag_pipeline.query(text)
            return rag_result['response']

    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja el comando /start"""
        welcome_message = """🏥 *Asistente Médico Virtual*

¡Bienvenido! Soy tu asistente médico por voz y texto.

*¿Cómo usarme?*
📝 Envía mensajes de texto con tus consultas
🎤 Envía notas de voz para interactuar por voz

*Puedo ayudarte con:*
• Información sobre medicamentos comunes
• Primeros auxilios básicos
• Síntomas y tratamientos generales
• Dosis y administración

*Comandos disponibles:*
/start - Mostrar este mensaje
/help - Ayuda y ejemplos
/info - Información del bot

⚠️ *Importante:* Este bot es informativo. Para diagnósticos, consulta un profesional.

¿En qué puedo ayudarte?"""

        await update.message.reply_text(
            welcome_message,
            parse_mode='Markdown'
        )

    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja el comando /help"""
        help_message = """📚 *Ayuda - Asistente Médico*

*Ejemplos de preguntas por texto:*
• "¿Cuál es la dosis de paracetamol?"
• "¿Cómo tratar la fiebre en niños?"
• "Efectos secundarios del ibuprofeno"
• "¿Qué hacer en caso de quemadura?"

*Uso de voz:*
1️⃣ Mantén presionado el botón de micrófono 🎤
2️⃣ Haz tu pregunta claramente
3️⃣ Suelta el botón
4️⃣ Recibirás respuesta en texto y voz

*Consejos:*
✓ Habla claro y sin ruido de fondo
✓ Sé específico en tus preguntas
✓ Revisa la respuesta antes de seguir indicaciones

¿Algo más en lo que pueda ayudarte?"""

        await update.message.reply_text(
            help_message,
            parse_mode='Markdown'
        )

    async def info_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja el comando /info"""
        info_message = """ℹ️ *Información del Bot*

*Tecnologías utilizadas:*
🤖 Dialogflow ES - NLU y gestión conversacional
🧠 Gemini 2.5 Flash - Generación de respuestas
📚 ChromaDB - Base de datos vectorial
🎤 Whisper - Speech-to-Text
🔊 pyttsx3 - Text-to-Speech
📱 python-telegram-bot - Integración

*Arquitectura:*
RAG (Retrieval-Augmented Generation) con búsqueda semántica en base de conocimiento médico.

*Desarrollado para:*
Evaluación Final - Herramientas de IA Clásica
Máster en IA, Cloud Computing y DevOps

*Limitaciones:*
Este bot NO sustituye consulta médica profesional. Solo proporciona información general."""

        await update.message.reply_text(
            info_message,
            parse_mode='Markdown'
        )

    async def handle_text_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja mensajes de texto"""
        try:
            user_message = update.message.text
            user_id = update.effective_user.id
            session_id = f"telegram_{user_id}"

            logger.info(f"Mensaje de {user_id}: {user_message}")

            # Mostrar indicador de escritura
            await update.message.chat.send_action("typing")

            # Obtener respuesta de Dialogflow o RAG
            response_text = self.get_dialogflow_response(user_message, session_id)

            # Enviar respuesta
            await update.message.reply_text(response_text)

            logger.info(f"Respuesta enviada a {user_id}")

        except Exception as e:
            logger.error(f"Error manejando mensaje de texto: {str(e)}")
            await update.message.reply_text(
                "Lo siento, ocurrió un error procesando tu mensaje. Intenta de nuevo."
            )

    async def handle_voice_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja mensajes de voz"""
        try:
            user_id = update.effective_user.id
            session_id = f"telegram_{user_id}"

            logger.info(f"Nota de voz recibida de {user_id}")

            # Mostrar indicador de procesamiento
            await update.message.chat.send_action("typing")

            # Descargar archivo de voz
            voice: Voice = update.message.voice
            voice_file = await voice.get_file()

            # Crear ruta temporal
            timestamp = int(datetime.now().timestamp())
            input_audio_path = self.audio_dir / f"voice_input_{user_id}_{timestamp}.ogg"
            output_audio_path = self.audio_dir / f"voice_output_{user_id}_{timestamp}.wav"

            # Descargar audio
            await voice_file.download_to_drive(input_audio_path)

            logger.info(f"Audio descargado: {input_audio_path}")

            # Transcribir audio
            await update.message.chat.send_action("typing")
            transcription = self.voice_interface.stt.transcribe_audio_file(
                str(input_audio_path),
                language="es"
            )

            if not transcription['success']:
                await update.message.reply_text(
                    "❌ No pude entender el audio. Intenta de nuevo hablando más claro."
                )
                return

            user_text = transcription['text']
            logger.info(f"Transcripción: {user_text}")

            # Enviar transcripción al usuario
            await update.message.reply_text(f"📝 Escuché: _{user_text}_", parse_mode='Markdown')

            # Obtener respuesta
            await update.message.chat.send_action("typing")
            response_text = self.get_dialogflow_response(user_text, session_id)

            # Sintetizar respuesta a voz
            await update.message.chat.send_action("record_voice")
            synthesis = self.voice_interface.tts.synthesize_to_file(
                response_text,
                str(output_audio_path)
            )

            if synthesis['success'] and os.path.exists(output_audio_path):
                # Enviar respuesta en texto
                await update.message.reply_text(response_text)

                # Enviar respuesta en voz
                with open(output_audio_path, 'rb') as audio_file:
                    await update.message.reply_voice(voice=audio_file)

                logger.info(f"Respuesta de voz enviada a {user_id}")
            else:
                # Solo enviar texto si falla la síntesis
                await update.message.reply_text(response_text)
                logger.warning("Síntesis de voz falló, solo se envió texto")

            # Limpiar archivos temporales
            try:
                if input_audio_path.exists():
                    input_audio_path.unlink()
                if output_audio_path.exists():
                    output_audio_path.unlink()
            except Exception as e:
                logger.warning(f"Error limpiando archivos temporales: {str(e)}")

        except Exception as e:
            logger.error(f"Error manejando mensaje de voz: {str(e)}", exc_info=True)
            await update.message.reply_text(
                "Lo siento, ocurrió un error procesando tu nota de voz. Intenta de nuevo."
            )

    async def error_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Maneja errores del bot"""
        logger.error(f"Error en bot: {context.error}", exc_info=context.error)

    def run(self):
        """Ejecuta el bot"""
        logger.info("Iniciando bot de Telegram...")

        # Crear aplicación
        application = Application.builder().token(self.token).build()

        # Registrar handlers
        application.add_handler(CommandHandler("start", self.start_command))
        application.add_handler(CommandHandler("help", self.help_command))
        application.add_handler(CommandHandler("info", self.info_command))

        # Handlers de mensajes
        application.add_handler(MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            self.handle_text_message
        ))
        application.add_handler(MessageHandler(
            filters.VOICE,
            self.handle_voice_message
        ))

        # Handler de errores
        application.add_error_handler(self.error_handler)

        # Iniciar bot
        logger.info(f"""
{'='*60}
🤖 Bot de Telegram iniciado
Token configurado: ✓
Dialogflow: {'✓' if self.session_client else '✗ (usando RAG directo)'}
Voice Interface: ✓
RAG Pipeline: ✓

El bot está escuchando...
{'='*60}
""")

        # Polling mode
        application.run_polling(allowed_updates=Update.ALL_TYPES)


def main():
    """Función principal"""
    try:
        bot = MedicalAssistantBot()
        bot.run()
    except KeyboardInterrupt:
        logger.info("\nBot detenido por el usuario")
    except Exception as e:
        logger.error(f"Error fatal: {str(e)}", exc_info=True)


if __name__ == "__main__":
    main()
