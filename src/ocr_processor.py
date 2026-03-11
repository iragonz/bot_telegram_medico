"""
OCR Processor - Extracción de texto de documentos e imágenes
Soporta PDFs, imágenes y validación con Regex
"""

import os
import re
import json
import logging
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime

import pytesseract
from PIL import Image
from pdf2image import convert_from_path

# Configurar logging (con encoding utf-8 para Windows)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/ocr_processor.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class OCRProcessor:
    """Procesa documentos usando OCR y extrae información estructurada"""

    def __init__(self, input_dir: str = "documents", output_dir: str = "processed_documents"):
        self.input_dir = Path(input_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

        # Configurar Tesseract para español
        self.tesseract_config = '--lang spa --psm 3'

        # Patrones Regex para validación y extracción
        self.regex_patterns = {
            'medicamento': r'(?i)(paracetamol|ibuprofeno|amoxicilina|omeprazol|aspirina)',
            'dosis': r'\d+\s*(mg|g|ml|mcg)',
            'frecuencia': r'cada\s+\d+\s+(horas|días|hora|día)',
            'email': r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
            'telefono': r'\+?\d{1,3}[\s-]?\d{3}[\s-]?\d{3}[\s-]?\d{3}',
            'fecha': r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}',
        }

        logger.info(f"OCR Processor inicializado - Input: {self.input_dir}, Output: {self.output_dir}")

    def process_image(self, image_path: Path) -> str:
        """Extrae texto de una imagen usando OCR"""
        try:
            logger.info(f"Procesando imagen: {image_path}")
            image = Image.open(image_path)

            # Preprocesamiento de imagen para mejor OCR
            image = image.convert('L')  # Convertir a escala de grises

            # Realizar OCR
            text = pytesseract.image_to_string(image, config=self.tesseract_config)

            logger.info(f"Texto extraído: {len(text)} caracteres")
            return text.strip()

        except Exception as e:
            logger.error(f"Error procesando imagen {image_path}: {str(e)}")
            return ""

    def process_pdf(self, pdf_path: Path) -> str:
        """Extrae texto de un PDF usando OCR"""
        try:
            logger.info(f"Procesando PDF: {pdf_path}")

            # Convertir PDF a imágenes
            images = convert_from_path(pdf_path, dpi=300)

            full_text = []
            for i, image in enumerate(images):
                logger.info(f"Procesando página {i+1}/{len(images)}")

                # Realizar OCR en cada página
                page_text = pytesseract.image_to_string(image, config=self.tesseract_config)
                full_text.append(page_text)

            combined_text = "\n\n".join(full_text)
            logger.info(f"PDF procesado: {len(combined_text)} caracteres extraídos")

            return combined_text.strip()

        except Exception as e:
            logger.error(f"Error procesando PDF {pdf_path}: {str(e)}")
            return ""

    def extract_entities_with_regex(self, text: str) -> Dict[str, List[str]]:
        """Extrae entidades usando patrones Regex"""
        entities = {}

        for entity_type, pattern in self.regex_patterns.items():
            matches = re.findall(pattern, text)
            if matches:
                # Limpiar y deduplicar matches
                entities[entity_type] = list(set([str(m).strip() for m in matches]))
                logger.info(f"Encontradas {len(entities[entity_type])} entidades de tipo '{entity_type}'")

        return entities

    def clean_text(self, text: str) -> str:
        """Limpia y normaliza el texto extraído"""
        # Eliminar múltiples espacios en blanco
        text = re.sub(r'\s+', ' ', text)

        # Eliminar caracteres especiales problemáticos
        text = re.sub(r'[^\w\s\.,;:¿?¡!\-\(\)\[\]áéíóúñÁÉÍÓÚÑ]', '', text)

        # Normalizar saltos de línea
        text = re.sub(r'\n\s*\n', '\n\n', text)

        return text.strip()

    def process_text_file(self, txt_path: Path) -> str:
        """Lee directamente un archivo de texto (sin OCR)"""
        try:
            logger.info(f"Leyendo archivo de texto: {txt_path}")

            with open(txt_path, 'r', encoding='utf-8') as f:
                text = f.read()

            logger.info(f"Texto leído: {len(text)} caracteres")
            return text.strip()

        except Exception as e:
            logger.error(f"Error leyendo archivo de texto {txt_path}: {str(e)}")
            return ""

    def process_document(self, file_path: Path) -> Optional[Dict]:
        """Procesa un documento completo y retorna la información extraída"""
        try:
            # Determinar tipo de archivo
            file_ext = file_path.suffix.lower()

            if file_ext in ['.png', '.jpg', '.jpeg', '.tiff', '.bmp']:
                raw_text = self.process_image(file_path)
            elif file_ext == '.pdf':
                raw_text = self.process_pdf(file_path)
            elif file_ext == '.txt':
                raw_text = self.process_text_file(file_path)
            else:
                logger.warning(f"Formato de archivo no soportado: {file_ext}")
                return None

            if not raw_text:
                logger.warning(f"No se pudo extraer texto de {file_path}")
                return None

            # Limpiar texto
            cleaned_text = self.clean_text(raw_text)

            # Extraer entidades con Regex
            entities = self.extract_entities_with_regex(cleaned_text)

            # Preparar resultado
            result = {
                'filename': file_path.name,
                'file_type': file_ext,
                'processed_at': datetime.now().isoformat(),
                'raw_text': raw_text,
                'cleaned_text': cleaned_text,
                'entities': entities,
                'text_length': len(cleaned_text),
                'entity_count': sum(len(v) for v in entities.values())
            }

            return result

        except Exception as e:
            logger.error(f"Error procesando documento {file_path}: {str(e)}")
            return None

    def process_all_documents(self) -> List[Dict]:
        """Procesa todos los documentos en el directorio de entrada"""
        results = []

        # Buscar todos los archivos soportados
        supported_extensions = ['.pdf', '.png', '.jpg', '.jpeg', '.tiff', '.bmp', '.txt']
        files = []

        for ext in supported_extensions:
            files.extend(self.input_dir.glob(f'*{ext}'))
            files.extend(self.input_dir.glob(f'*{ext.upper()}'))

        logger.info(f"Encontrados {len(files)} documentos para procesar")

        for file_path in files:
            logger.info(f"\n{'='*60}\nProcesando: {file_path.name}\n{'='*60}")

            result = self.process_document(file_path)

            if result:
                results.append(result)

                # Guardar resultado individual
                output_file = self.output_dir / f"{file_path.stem}_processed.json"
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(result, f, ensure_ascii=False, indent=2)

                logger.info(f"✓ Procesado exitosamente: {file_path.name}")
            else:
                logger.error(f"✗ Error procesando: {file_path.name}")

        # Guardar resumen de todos los documentos
        summary_file = self.output_dir / "processing_summary.json"
        summary = {
            'total_documents': len(files),
            'successfully_processed': len(results),
            'failed': len(files) - len(results),
            'processed_at': datetime.now().isoformat(),
            'documents': [
                {
                    'filename': r['filename'],
                    'text_length': r['text_length'],
                    'entity_count': r['entity_count']
                }
                for r in results
            ]
        }

        with open(summary_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)

        logger.info(f"\n{'='*60}")
        logger.info(f"Procesamiento completado: {len(results)}/{len(files)} documentos exitosos")
        logger.info(f"Resumen guardado en: {summary_file}")
        logger.info(f"{'='*60}\n")

        return results

    def create_knowledge_base_text(self, results: List[Dict]) -> str:
        """Crea un texto unificado para la base de conocimiento"""
        knowledge_texts = []

        for result in results:
            # Crear entrada estructurada
            entry = f"""
# Documento: {result['filename']}
Procesado: {result['processed_at']}

## Contenido:
{result['cleaned_text']}

## Entidades identificadas:
"""
            for entity_type, values in result['entities'].items():
                entry += f"- {entity_type}: {', '.join(values)}\n"

            knowledge_texts.append(entry)

        # Combinar todos los textos
        full_knowledge = "\n\n" + "="*80 + "\n\n".join(knowledge_texts)

        # Guardar texto unificado
        kb_file = self.output_dir / "knowledge_base.txt"
        with open(kb_file, 'w', encoding='utf-8') as f:
            f.write(full_knowledge)

        logger.info(f"Base de conocimiento creada: {kb_file}")
        logger.info(f"Tamaño total: {len(full_knowledge)} caracteres")

        return full_knowledge


def main():
    """Función principal para ejecutar el procesamiento OCR"""
    logger.info("=== Iniciando procesamiento OCR ===")

    # Crear procesador
    processor = OCRProcessor()

    # Verificar que exista el directorio de documentos
    if not processor.input_dir.exists():
        processor.input_dir.mkdir(exist_ok=True)
        logger.warning(f"Directorio {processor.input_dir} creado. Añade documentos y vuelve a ejecutar.")
        return

    # Procesar todos los documentos
    results = processor.process_all_documents()

    if results:
        # Crear base de conocimiento unificada
        processor.create_knowledge_base_text(results)
        logger.info("✓ Procesamiento completado exitosamente")
    else:
        logger.warning("No se procesaron documentos. Verifica el directorio 'documents'")


if __name__ == "__main__":
    main()
