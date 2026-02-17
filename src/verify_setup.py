"""
Script de verificación del setup del sistema
Verifica que todas las dependencias y configuraciones están correctas
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Colores para terminal
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'

def print_check(name, status, message=""):
    """Imprime resultado de verificación"""
    symbol = "✓" if status else "✗"
    color = Colors.GREEN if status else Colors.RED
    print(f"{color}{symbol}{Colors.RESET} {name}", end="")
    if message:
        print(f" - {message}")
    else:
        print()

def verify_python_version():
    """Verifica versión de Python"""
    version = sys.version_info
    is_valid = version.major == 3 and version.minor >= 9
    version_str = f"{version.major}.{version.minor}.{version.micro}"

    print_check(
        "Python Version",
        is_valid,
        f"v{version_str} {'(OK)' if is_valid else '(Requiere 3.9+)'}"
    )
    return is_valid

def verify_environment_variables():
    """Verifica variables de entorno"""
    load_dotenv()

    required_vars = {
        'GEMINI_API_KEY': 'Gemini API Key',
        'TELEGRAM_BOT_TOKEN': 'Telegram Bot Token',
    }

    optional_vars = {
        'DIALOGFLOW_PROJECT_ID': 'Dialogflow Project ID',
        'GOOGLE_APPLICATION_CREDENTIALS': 'Google Credentials File',
    }

    print(f"\n{Colors.BOLD}Variables de Entorno:{Colors.RESET}")

    all_valid = True

    for var, name in required_vars.items():
        value = os.getenv(var)
        is_set = bool(value and value != f"tu_{var.lower()}")
        print_check(name, is_set, var if is_set else "No configurada")
        all_valid = all_valid and is_set

    for var, name in optional_vars.items():
        value = os.getenv(var)
        is_set = bool(value)
        print_check(
            f"{name} (opcional)",
            is_set,
            "Configurada" if is_set else "No configurada (OK para RAG directo)"
        )

    return all_valid

def verify_directories():
    """Verifica estructura de directorios"""
    print(f"\n{Colors.BOLD}Estructura de Directorios:{Colors.RESET}")

    required_dirs = [
        'src',
        'documents',
        'processed_documents',
        'chroma_db',
        'audio_files',
        'logs',
        'dialogflow_config'
    ]

    all_exist = True

    for dir_name in required_dirs:
        dir_path = Path(dir_name)
        exists = dir_path.exists()

        if not exists:
            try:
                dir_path.mkdir(exist_ok=True)
                exists = True
                status_msg = "Creado"
            except Exception as e:
                status_msg = f"Error: {str(e)}"
        else:
            status_msg = "Existe"

        print_check(f"Directorio '{dir_name}'", exists, status_msg)
        all_exist = all_exist and exists

    return all_exist

def verify_dependencies():
    """Verifica dependencias de Python"""
    print(f"\n{Colors.BOLD}Dependencias de Python:{Colors.RESET}")

    dependencies = {
        'google.generativeai': 'Google Generative AI (Gemini)',
        'chromadb': 'ChromaDB',
        'sentence_transformers': 'Sentence Transformers',
        'telegram': 'python-telegram-bot',
        'whisper': 'OpenAI Whisper',
        'pyttsx3': 'pyttsx3 (TTS)',
        'pytesseract': 'pytesseract (OCR)',
        'flask': 'Flask',
        'PIL': 'Pillow (imagen)',
        'google.cloud.dialogflow_v2': 'Dialogflow Client (opcional)'
    }

    all_installed = True

    for module, name in dependencies.items():
        try:
            __import__(module)
            print_check(name, True, "Instalado")
        except ImportError:
            print_check(name, False, "No instalado")
            all_installed = False

    return all_installed

def verify_external_tools():
    """Verifica herramientas externas"""
    print(f"\n{Colors.BOLD}Herramientas Externas:{Colors.RESET}")

    # Tesseract
    try:
        import pytesseract
        pytesseract.get_tesseract_version()
        tesseract_ok = True
        tesseract_msg = "Instalado"
    except Exception:
        tesseract_ok = False
        tesseract_msg = "No encontrado - Instalar Tesseract OCR"

    print_check("Tesseract OCR", tesseract_ok, tesseract_msg)

    return tesseract_ok

def verify_api_connections():
    """Verifica conexiones a APIs"""
    print(f"\n{Colors.BOLD}Conexiones API:{Colors.RESET}")

    load_dotenv()

    # Gemini
    try:
        import google.generativeai as genai
        api_key = os.getenv('GEMINI_API_KEY')

        if api_key and api_key != 'tu_gemini_api_key_aqui':
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-2.5-flash')
            # Test simple
            response = model.generate_content("Test")
            gemini_ok = True
            gemini_msg = "Conectado"
        else:
            gemini_ok = False
            gemini_msg = "API key no configurada"
    except Exception as e:
        gemini_ok = False
        gemini_msg = f"Error: {str(e)[:50]}"

    print_check("Gemini API", gemini_ok, gemini_msg)

    # Telegram
    try:
        from telegram import Bot
        token = os.getenv('TELEGRAM_BOT_TOKEN')

        if token and token != 'tu_token_de_telegram':
            import asyncio
            bot = Bot(token=token)

            # Test async
            async def test_bot():
                return await bot.get_me()

            loop = asyncio.get_event_loop()
            bot_info = loop.run_until_complete(test_bot())

            telegram_ok = True
            telegram_msg = f"Conectado (@{bot_info.username})"
        else:
            telegram_ok = False
            telegram_msg = "Token no configurado"
    except Exception as e:
        telegram_ok = False
        telegram_msg = f"Error: {str(e)[:50]}"

    print_check("Telegram Bot", telegram_ok, telegram_msg)

    # Dialogflow (opcional)
    try:
        from google.cloud import dialogflow_v2 as dialogflow
        credentials_path = os.getenv('GOOGLE_APPLICATION_CREDENTIALS')

        if credentials_path and Path(credentials_path).exists():
            session_client = dialogflow.SessionsClient()
            dialogflow_ok = True
            dialogflow_msg = "Configurado"
        else:
            dialogflow_ok = False
            dialogflow_msg = "Credenciales no encontradas (OK para RAG directo)"
    except Exception as e:
        dialogflow_ok = False
        dialogflow_msg = f"No configurado (OK para RAG directo)"

    print_check("Dialogflow (opcional)", True, dialogflow_msg)

    return gemini_ok and telegram_ok

def verify_vector_db():
    """Verifica base de datos vectorial"""
    print(f"\n{Colors.BOLD}Base de Datos Vectorial:{Colors.RESET}")

    try:
        import chromadb
        from chromadb.config import Settings

        client = chromadb.PersistentClient(
            path="./chroma_db",
            settings=Settings(anonymized_telemetry=False)
        )

        try:
            collection = client.get_collection(name="medical_knowledge")
            count = collection.count()
            chroma_ok = True
            chroma_msg = f"{count} documentos en colección"
        except Exception:
            chroma_ok = True
            chroma_msg = "Base de datos vacía (OK, añade documentos)"

    except Exception as e:
        chroma_ok = False
        chroma_msg = f"Error: {str(e)}"

    print_check("ChromaDB", chroma_ok, chroma_msg)

    return chroma_ok

def main():
    """Función principal de verificación"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}")
    print("   VERIFICACIÓN DEL SISTEMA - Asistente Médico Virtual")
    print(f"{'='*60}{Colors.RESET}\n")

    results = {}

    results['python'] = verify_python_version()
    results['env_vars'] = verify_environment_variables()
    results['directories'] = verify_directories()
    results['dependencies'] = verify_dependencies()
    results['external'] = verify_external_tools()
    results['apis'] = verify_api_connections()
    results['vector_db'] = verify_vector_db()

    # Resumen
    print(f"\n{Colors.BOLD}{'='*60}")
    print("RESUMEN")
    print(f"{'='*60}{Colors.RESET}\n")

    total_checks = len(results)
    passed_checks = sum(1 for v in results.values() if v)

    for name, status in results.items():
        symbol = "✓" if status else "✗"
        color = Colors.GREEN if status else Colors.RED
        print(f"{color}{symbol} {name.replace('_', ' ').title()}{Colors.RESET}")

    print(f"\n{Colors.BOLD}Total: {passed_checks}/{total_checks} verificaciones pasadas{Colors.RESET}")

    if passed_checks == total_checks:
        print(f"\n{Colors.GREEN}{Colors.BOLD}✓ Sistema completamente configurado{Colors.RESET}")
        print(f"\n{Colors.YELLOW}Próximos pasos:{Colors.RESET}")
        print("1. Añadir documentos médicos a 'documents/'")
        print("2. Ejecutar: python src/ocr_processor.py")
        print("3. Ejecutar: python src/vector_db_ingestion.py")
        print("4. Iniciar bot: python src/telegram_bot.py")
    else:
        print(f"\n{Colors.RED}{Colors.BOLD}✗ Hay configuraciones pendientes{Colors.RESET}")
        print(f"\n{Colors.YELLOW}Revisa los elementos marcados con ✗ arriba{Colors.RESET}")

    print()


if __name__ == "__main__":
    main()
