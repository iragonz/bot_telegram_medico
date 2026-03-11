"""
Voice Services - Servicios de Speech-to-Text y Text-to-Speech
Integración con Whisper (STT) y pyttsx3 (TTS) - Open Source
"""

import os
import time
import logging
import tempfile
from pathlib import Path
from typing import Optional

import whisper
import pyttsx3
import numpy as np

# Configurar logging (con encoding utf-8 para Windows)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/voice_services.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class SpeechToText:
    """Servicio de conversión de voz a texto usando Whisper"""

    def __init__(self, model_size: str = "base"):
        """
        Inicializa Whisper
        model_size: tiny, base, small, medium, large (más grande = más preciso pero más lento)
        """
        logger.info(f"Cargando modelo Whisper '{model_size}'...")
        self.model = whisper.load_model(model_size)
        logger.info(f"Modelo Whisper '{model_size}' cargado correctamente")

    def transcribe_audio_file(
        self,
        audio_file_path: str,
        language: str = "es"
    ) -> dict:
        """
        Transcribe un archivo de audio a texto

        Args:
            audio_file_path: Ruta al archivo de audio
            language: Código de idioma (es, en, etc.)

        Returns:
            dict con 'text', 'language', 'segments'
        """
        try:
            logger.info(f"Transcribiendo archivo: {audio_file_path}")

            # Transcribir con Whisper
            result = self.model.transcribe(
                audio_file_path,
                language=language,
                fp16=False  # Mejor compatibilidad
            )

            transcribed_text = result["text"].strip()

            logger.info(f"Transcripción completada: {len(transcribed_text)} caracteres")
            logger.info(f"Texto: {transcribed_text[:100]}...")

            return {
                'text': transcribed_text,
                'language': result.get('language', language),
                'segments': result.get('segments', []),
                'success': True
            }

        except Exception as e:
            logger.error(f"Error transcribiendo audio: {str(e)}")
            return {
                'text': '',
                'error': str(e),
                'success': False
            }

    def transcribe_audio_bytes(
        self,
        audio_bytes: bytes,
        format: str = "ogg",
        language: str = "es"
    ) -> dict:
        """
        Transcribe audio desde bytes (útil para Telegram)

        Args:
            audio_bytes: Audio en bytes
            format: Formato del audio (ogg, mp3, wav)
            language: Código de idioma

        Returns:
            dict con transcripción
        """
        try:
            # Crear archivo temporal
            with tempfile.NamedTemporaryFile(suffix=f'.{format}', delete=False) as temp_file:
                temp_file.write(audio_bytes)
                temp_path = temp_file.name

            # Transcribir
            result = self.transcribe_audio_file(temp_path, language)

            # Limpiar archivo temporal
            try:
                os.unlink(temp_path)
            except Exception:
                pass

            return result

        except Exception as e:
            logger.error(f"Error transcribiendo bytes: {str(e)}")
            return {
                'text': '',
                'error': str(e),
                'success': False
            }


class TextToSpeech:
    """Servicio de conversión de texto a voz usando pyttsx3"""

    def __init__(self, rate: int = 150, volume: float = 0.9):
        """
        Inicializa pyttsx3

        Args:
            rate: Velocidad de habla (palabras por minuto)
            volume: Volumen (0.0 a 1.0)
        """
        logger.info("Inicializando motor TTS (pyttsx3)...")

        self.engine = pyttsx3.init()

        # Configurar voz
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('volume', volume)

        # Intentar configurar voz en español
        voices = self.engine.getProperty('voices')

        spanish_voice = None
        for voice in voices:
            # Buscar voz en español
            if 'spanish' in voice.name.lower() or 'español' in voice.name.lower():
                spanish_voice = voice.id
                break
            # En Windows, buscar voces que contengan 'ES' o 'MX'
            elif any(code in voice.id for code in ['ES', 'MX', 'AR']):
                spanish_voice = voice.id
                break

        if spanish_voice:
            self.engine.setProperty('voice', spanish_voice)
            logger.info(f"Voz en español configurada")
        else:
            logger.warning("No se encontró voz en español, usando voz por defecto")

        logger.info("Motor TTS inicializado correctamente")

    def synthesize_to_file(
        self,
        text: str,
        output_file: str = None
    ) -> dict:
        """
        Sintetiza texto a archivo de audio

        Args:
            text: Texto a sintetizar
            output_file: Ruta del archivo de salida (opcional)

        Returns:
            dict con 'file_path', 'success'
        """
        try:
            # Generar nombre de archivo si no se proporciona
            if not output_file:
                timestamp = int(time.time() * 1000)
                output_file = f"audio_files/tts_output_{timestamp}.wav"

            # Crear directorio si no existe
            Path(output_file).parent.mkdir(parents=True, exist_ok=True)

            logger.info(f"Sintetizando texto a: {output_file}")
            logger.info(f"Texto: {text[:100]}...")

            # Sintetizar
            self.engine.save_to_file(text, output_file)
            self.engine.runAndWait()

            logger.info(f"Síntesis completada: {output_file}")

            return {
                'file_path': output_file,
                'success': True
            }

        except Exception as e:
            logger.error(f"Error sintetizando voz: {str(e)}")
            return {
                'file_path': None,
                'error': str(e),
                'success': False
            }

    def synthesize_to_bytes(self, text: str) -> Optional[bytes]:
        """
        Sintetiza texto y devuelve bytes (útil para Telegram)

        Args:
            text: Texto a sintetizar

        Returns:
            bytes del audio o None
        """
        try:
            # Crear archivo temporal
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
                temp_path = temp_file.name

            # Sintetizar a archivo temporal
            result = self.synthesize_to_file(text, temp_path)

            if result['success']:
                # Leer bytes
                with open(temp_path, 'rb') as f:
                    audio_bytes = f.read()

                # Limpiar archivo temporal
                try:
                    os.unlink(temp_path)
                except Exception:
                    pass

                return audio_bytes
            else:
                return None

        except Exception as e:
            logger.error(f"Error sintetizando a bytes: {str(e)}")
            return None


class VoiceInterface:
    """Interfaz unificada para STT y TTS"""

    def __init__(self, whisper_model: str = "base", tts_rate: int = 150):
        """Inicializa ambos servicios de voz"""
        logger.info("=== Inicializando Voice Interface ===")

        self.stt = SpeechToText(model_size=whisper_model)
        self.tts = TextToSpeech(rate=tts_rate)

        logger.info("Voice Interface inicializada correctamente")

    def voice_to_voice(
        self,
        input_audio_path: str,
        response_text: str,
        output_audio_path: str = None
    ) -> dict:
        """
        Procesa voz -> texto -> respuesta -> voz

        Args:
            input_audio_path: Audio de entrada
            response_text: Respuesta en texto
            output_audio_path: Archivo de salida (opcional)

        Returns:
            dict con transcripción y audio de respuesta
        """
        try:
            # 1. Transcribir audio de entrada
            transcription = self.stt.transcribe_audio_file(input_audio_path)

            if not transcription['success']:
                return {
                    'success': False,
                    'error': 'Error en transcripción',
                    'transcription': transcription
                }

            # 2. Sintetizar respuesta
            synthesis = self.tts.synthesize_to_file(response_text, output_audio_path)

            return {
                'success': True,
                'transcription': transcription,
                'synthesis': synthesis,
                'input_text': transcription['text'],
                'output_audio': synthesis.get('file_path')
            }

        except Exception as e:
            logger.error(f"Error en voice_to_voice: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }


def main():
    """Función principal para probar los servicios de voz"""
    logger.info("=== Probando Voice Services ===\n")

    # Inicializar servicios
    voice_interface = VoiceInterface(whisper_model="base")

    # Prueba de TTS
    logger.info("\n--- Prueba de Text-to-Speech ---")
    test_text = "Hola, soy tu asistente médico virtual. ¿En qué puedo ayudarte hoy?"

    tts_result = voice_interface.tts.synthesize_to_file(
        test_text,
        "audio_files/test_tts.wav"
    )

    if tts_result['success']:
        logger.info(f"✓ TTS exitoso: {tts_result['file_path']}")
    else:
        logger.error(f"✗ TTS falló: {tts_result.get('error')}")

    # Prueba de STT (si existe un archivo de audio de prueba)
    logger.info("\n--- Prueba de Speech-to-Text ---")
    test_audio = "audio_files/test_tts.wav"  # Usar el audio recién generado

    if os.path.exists(test_audio):
        stt_result = voice_interface.stt.transcribe_audio_file(test_audio)

        if stt_result['success']:
            logger.info(f"✓ STT exitoso: {stt_result['text']}")
        else:
            logger.error(f"✗ STT falló: {stt_result.get('error')}")
    else:
        logger.info("No hay archivo de audio de prueba disponible")


if __name__ == "__main__":
    main()
