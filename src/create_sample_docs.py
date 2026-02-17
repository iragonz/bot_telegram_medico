"""
Script para crear documentos de muestra en formato procesable
Convierte el TXT de muestra a formatos que el OCR pueda procesar
"""

import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def create_sample_image():
    """Crea una imagen de muestra del documento de paracetamol"""

    # Leer el archivo de texto
    txt_path = Path("documents/muestra_paracetamol.txt")

    if not txt_path.exists():
        print(f"❌ No se encontró {txt_path}")
        return

    with open(txt_path, 'r', encoding='utf-8') as f:
        text = f.read()

    # Crear imagen
    img_width = 2480  # A4 at 300 DPI
    img_height = 3508

    # Fondo blanco
    image = Image.new('RGB', (img_width, img_height), color='white')
    draw = ImageDraw.Draw(image)

    # Configurar fuente (usa fuente del sistema)
    try:
        # Intentar usar una fuente del sistema
        font = ImageFont.truetype("arial.ttf", 40)
        font_title = ImageFont.truetype("arialbd.ttf", 60)
    except:
        # Si no hay fuente disponible, usar default
        font = ImageFont.load_default()
        font_title = ImageFont.load_default()

    # Dibujar texto
    y_position = 100
    x_margin = 150
    line_height = 60

    lines = text.split('\n')

    for i, line in enumerate(lines):
        if not line.strip():
            y_position += line_height // 2
            continue

        # Usar fuente más grande para títulos (líneas en mayúsculas)
        if line.isupper() or line.startswith('PARACETAMOL'):
            current_font = font_title
            draw.text((x_margin, y_position), line, fill='black', font=current_font)
        else:
            current_font = font
            draw.text((x_margin, y_position), line, fill='black', font=current_font)

        y_position += line_height

        # Si llegamos al final de la página, detener
        if y_position > img_height - 200:
            break

    # Guardar imagen
    output_path = Path("documents/paracetamol_prospecto.png")
    image.save(output_path, dpi=(300, 300))

    print(f"✓ Imagen creada: {output_path}")
    print(f"  Tamaño: {output_path.stat().st_size / 1024:.1f} KB")

    return output_path


def create_simple_text_as_image():
    """Crea una versión más simple como imagen"""

    sample_text = """PARACETAMOL
Comprimidos 500 mg

COMPOSICIÓN
Cada comprimido contiene 500 mg de paracetamol.

INDICACIONES
Tratamiento del dolor leve a moderado y estados febriles.

POSOLOGÍA
Adultos y niños mayores de 15 años:
- Dosis usual: 500-1000 mg cada 6-8 horas
- Dosis máxima diaria: 4000 mg (4 gramos)

Niños de 10 a 15 años:
- 500 mg cada 6 horas
- Dosis máxima: 2000 mg al día

ADVERTENCIAS
No exceder la dosis recomendada.
No usar más de 10 días sin consultar médico.
No combinar con otros medicamentos que contengan paracetamol.

EFECTOS ADVERSOS
Raros: erupciones cutáneas, mareos
Muy raros: hepatotoxicidad en sobredosis

EMBARAZO Y LACTANCIA
Se puede usar durante el embarazo siguiendo dosis recomendadas.
Compatible con lactancia materna.

CONSERVACIÓN
No requiere condiciones especiales.
Mantener fuera del alcance de los niños.
Periodo de validez: 3 años.
"""

    # Crear imagen simple
    img_width = 1654  # A4 ancho
    img_height = 2339  # A4 alto

    image = Image.new('RGB', (img_width, img_height), color='white')
    draw = ImageDraw.Draw(image)

    # Usar fuente por defecto
    try:
        font = ImageFont.truetype("arial.ttf", 28)
        font_title = ImageFont.truetype("arialbd.ttf", 42)
    except:
        font = ImageFont.load_default()
        font_title = ImageFont.load_default()

    y_position = 80
    x_margin = 100
    line_height = 45

    for line in sample_text.split('\n'):
        if not line.strip():
            y_position += line_height // 2
            continue

        if line.isupper():
            draw.text((x_margin, y_position), line, fill='black', font=font_title)
        else:
            draw.text((x_margin, y_position), line, fill='black', font=font)

        y_position += line_height

    # Guardar
    output_path = Path("documents/paracetamol_ficha.png")
    image.save(output_path)

    print(f"✓ Imagen simple creada: {output_path}")

    return output_path


def create_ibuprofeno_sample():
    """Crea un documento de muestra sobre ibuprofeno"""

    sample_text = """IBUPROFENO
Comprimidos 400 mg y 600 mg

COMPOSICIÓN
Cada comprimido de 400 mg contiene 400 mg de ibuprofeno.
Cada comprimido de 600 mg contiene 600 mg de ibuprofeno.

INDICACIONES TERAPÉUTICAS
- Dolor leve a moderado
- Inflamación
- Fiebre
- Artritis reumatoide
- Dolor menstrual

POSOLOGÍA
Adultos:
- 400-600 mg cada 6-8 horas
- Dosis máxima: 2400 mg al día
- Tomar con alimentos

Niños mayores de 12 años:
- 400 mg cada 6-8 horas
- Dosis máxima: 1600 mg al día

CONTRAINDICACIONES
- Úlcera péptica activa
- Hemorragia gastrointestinal
- Hipersensibilidad al ibuprofeno o AINEs
- Insuficiencia cardíaca grave
- Tercer trimestre de embarazo

EFECTOS ADVERSOS
Frecuentes:
- Molestias gastrointestinales
- Náuseas
- Dolor abdominal
- Dispepsia

Poco frecuentes:
- Úlcera péptica
- Sangrado gastrointestinal
- Mareos
- Cefalea

INTERACCIONES
- Anticoagulantes: aumenta riesgo de sangrado
- AAS: evitar uso combinado
- Antihipertensivos: puede reducir su efecto
- Metotrexato: aumenta toxicidad

EMBARAZO
Contraindicado en tercer trimestre.
Usar con precaución en primero y segundo trimestre.

LACTANCIA
Se excreta en pequeñas cantidades en leche materna.
Usar con precaución.
"""

    img_width = 1654
    img_height = 2339

    image = Image.new('RGB', (img_width, img_height), color='white')
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("arial.ttf", 28)
        font_title = ImageFont.truetype("arialbd.ttf", 42)
    except:
        font = ImageFont.load_default()
        font_title = ImageFont.load_default()

    y_position = 80
    x_margin = 100
    line_height = 45

    for line in sample_text.split('\n'):
        if not line.strip():
            y_position += line_height // 2
            continue

        if line.isupper() or line.startswith('IBUPROFENO'):
            draw.text((x_margin, y_position), line, fill='black', font=font_title)
        else:
            draw.text((x_margin, y_position), line, fill='black', font=font)

        y_position += line_height

        if y_position > img_height - 100:
            break

    output_path = Path("documents/ibuprofeno_ficha.png")
    image.save(output_path)

    print(f"✓ Ibuprofeno creado: {output_path}")

    return output_path


def main():
    """Crear todos los documentos de muestra"""
    print("=" * 60)
    print("Creando documentos de muestra para OCR")
    print("=" * 60)

    # Crear directorio si no existe
    docs_dir = Path("documents")
    docs_dir.mkdir(exist_ok=True)

    print("\n1. Creando imagen de paracetamol (completa)...")
    try:
        create_sample_image()
    except Exception as e:
        print(f"⚠ Error: {e}")
        print("  Intentando versión simple...")
        create_simple_text_as_image()

    print("\n2. Creando ficha simple de paracetamol...")
    create_simple_text_as_image()

    print("\n3. Creando ficha de ibuprofeno...")
    create_ibuprofeno_sample()

    print("\n" + "=" * 60)
    print("✓ Documentos de muestra creados")
    print("=" * 60)
    print("\nArchivos creados en 'documents/':")

    for file in Path("documents").glob("*.png"):
        size_kb = file.stat().st_size / 1024
        print(f"  - {file.name} ({size_kb:.1f} KB)")

    print("\nAhora puedes ejecutar:")
    print("  python src/ocr_processor.py")


if __name__ == "__main__":
    main()
