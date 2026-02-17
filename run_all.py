"""
Script de ejecución completa del pipeline
Ejecuta todo el proceso end-to-end del sistema
"""

import os
import sys
import time
import subprocess
from pathlib import Path

# Colores
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


def print_header(text):
    """Imprime encabezado"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}{Colors.RESET}\n")


def print_step(step_num, text):
    """Imprime paso"""
    print(f"{Colors.BOLD}{Colors.BLUE}[Paso {step_num}]{Colors.RESET} {text}")


def print_success(text):
    """Imprime éxito"""
    print(f"{Colors.GREEN}✓ {text}{Colors.RESET}")


def print_error(text):
    """Imprime error"""
    print(f"{Colors.RED}✗ {text}{Colors.RESET}")


def print_warning(text):
    """Imprime advertencia"""
    print(f"{Colors.YELLOW}⚠ {text}{Colors.RESET}")


def run_script(script_path, description):
    """Ejecuta un script Python"""
    try:
        print(f"\n{Colors.CYAN}Ejecutando: {description}...{Colors.RESET}")
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=False,
            text=True
        )

        if result.returncode == 0:
            print_success(f"{description} completado")
            return True
        else:
            print_error(f"{description} falló con código {result.returncode}")
            return False

    except Exception as e:
        print_error(f"Error ejecutando {description}: {str(e)}")
        return False


def check_files_exist(directory, pattern="*.*"):
    """Verifica si existen archivos en un directorio"""
    path = Path(directory)
    if not path.exists():
        return False

    files = list(path.glob(pattern))
    return len(files) > 0


def main():
    """Función principal"""
    print_header("ASISTENTE MÉDICO VIRTUAL - Pipeline Completo")

    print(f"{Colors.BOLD}Este script ejecutará todo el pipeline:{Colors.RESET}")
    print("1. Verificación del sistema")
    print("2. Procesamiento OCR de documentos")
    print("3. Ingesta a base de datos vectorial")
    print("4. Prueba del pipeline RAG")
    print("5. Inicio del bot de Telegram")

    print(f"\n{Colors.YELLOW}¿Deseas continuar? (s/n):{Colors.RESET} ", end="")

    if input().lower() != 's':
        print("Cancelado por el usuario.")
        return

    # Paso 1: Verificación
    print_header("Paso 1: Verificación del Sistema")
    print_step(1, "Verificando configuración...")

    if not run_script("src/verify_setup.py", "Verificación del sistema"):
        print_error("La verificación falló. Revisa la configuración antes de continuar.")
        print(f"\n{Colors.YELLOW}¿Deseas continuar de todos modos? (s/n):{Colors.RESET} ", end="")
        if input().lower() != 's':
            return

    # Paso 2: OCR
    print_header("Paso 2: Procesamiento OCR")

    # Verificar si hay documentos
    if not check_files_exist("documents", "*.*"):
        print_warning("No se encontraron documentos en 'documents/'")
        print(f"Por favor, añade documentos médicos (PDF, imágenes) al directorio 'documents/'")
        print(f"\n{Colors.YELLOW}¿Deseas continuar sin procesar documentos? (s/n):{Colors.RESET} ", end="")
        if input().lower() != 's':
            return
    else:
        print_step(2, "Procesando documentos con OCR...")
        run_script("src/ocr_processor.py", "Procesamiento OCR")

    # Paso 3: Ingesta
    print_header("Paso 3: Ingesta a Base de Datos Vectorial")

    # Verificar si hay documentos procesados
    if not check_files_exist("processed_documents", "*_processed.json"):
        print_warning("No se encontraron documentos procesados")
        print("El sistema funcionará pero no tendrá base de conocimiento.")
        print(f"\n{Colors.YELLOW}¿Deseas continuar? (s/n):{Colors.RESET} ", end="")
        if input().lower() != 's':
            return
    else:
        print_step(3, "Ingiriendo documentos a ChromaDB...")
        run_script("src/vector_db_ingestion.py", "Ingesta vectorial")

    # Paso 4: Test RAG
    print_header("Paso 4: Prueba del Pipeline RAG")
    print_step(4, "Probando consultas...")

    print(f"\n{Colors.YELLOW}¿Deseas ejecutar pruebas del RAG pipeline? (s/n):{Colors.RESET} ", end="")
    if input().lower() == 's':
        run_script("src/rag_pipeline.py", "Prueba de RAG")

    # Paso 5: Bot de Telegram
    print_header("Paso 5: Iniciar Bot de Telegram")

    print(f"{Colors.BOLD}Opciones de inicio:{Colors.RESET}")
    print("1. Bot de Telegram (recomendado)")
    print("2. Webhook Server (para Dialogflow)")
    print("3. Ambos (Webhook + Bot en segundo plano)")
    print("4. Salir")

    print(f"\n{Colors.YELLOW}Selecciona opción (1-4):{Colors.RESET} ", end="")
    option = input()

    if option == "1":
        print_step(5, "Iniciando Bot de Telegram...")
        print_warning("El bot se ejecutará en primer plano. Presiona Ctrl+C para detener.")
        time.sleep(2)
        os.system(f"{sys.executable} src/telegram_bot.py")

    elif option == "2":
        print_step(5, "Iniciando Webhook Server...")
        print_warning("El servidor se ejecutará en primer plano. Presiona Ctrl+C para detener.")
        print(f"\n{Colors.CYAN}No olvides:{Colors.RESET}")
        print("1. Iniciar ngrok: ngrok http 5000")
        print("2. Configurar URL en Dialogflow Fulfillment")
        time.sleep(3)
        os.system(f"{sys.executable} src/webhook_server.py")

    elif option == "3":
        print_step(5, "Iniciando Webhook Server y Bot...")
        print_warning("Webhook en primer plano, Bot en segundo plano")

        # Iniciar bot en segundo plano
        import threading

        def start_bot():
            os.system(f"{sys.executable} src/telegram_bot.py")

        bot_thread = threading.Thread(target=start_bot, daemon=True)
        bot_thread.start()

        time.sleep(2)
        print_success("Bot iniciado en segundo plano")

        print(f"\n{Colors.CYAN}No olvides:{Colors.RESET}")
        print("1. Iniciar ngrok: ngrok http 5000")
        print("2. Configurar URL en Dialogflow Fulfillment")
        time.sleep(3)

        # Iniciar webhook en primer plano
        os.system(f"{sys.executable} src/webhook_server.py")

    else:
        print("Saliendo...")
        return

    print_header("¡Pipeline Completado!")
    print_success("Todos los componentes han sido ejecutados")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Detenido por el usuario{Colors.RESET}")
    except Exception as e:
        print_error(f"Error: {str(e)}")
