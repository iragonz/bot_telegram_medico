"""
RAG Pipeline - Sistema de Retrieval-Augmented Generation
Integra búsqueda vectorial con Gemini 2.5 Flash para respuestas contextualizadas
"""

import os
import logging
from typing import List, Dict, Optional
from dotenv import load_dotenv

import google.generativeai as genai
from vector_db_ingestion import VectorDBManager

# Cargar variables de entorno
load_dotenv()

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/rag_pipeline.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class RAGPipeline:
    """Pipeline RAG completo: Retrieval + Generación con Gemini"""

    def __init__(
        self,
        gemini_api_key: Optional[str] = None,
        top_k: int = 3,
        similarity_threshold: float = 0.7
    ):
        # Configurar Gemini
        self.api_key = gemini_api_key or os.getenv('GEMINI_API_KEY')

        if not self.api_key:
            raise ValueError("Se requiere GEMINI_API_KEY en .env o como parámetro")

        genai.configure(api_key=self.api_key)

        # Inicializar modelo Gemini 2.5 Flash
        logger.info("Inicializando Gemini 2.5 Flash...")
        self.model = genai.GenerativeModel('gemini-2.5-flash')

        # Configuración de generación (optimizado para respuestas concisas)
        self.generation_config = {
            'temperature': 0.5,  # Más determinístico, menos verboso
            'top_p': 0.9,        # Menos variabilidad
            'top_k': 30,         # Vocabulario más enfocado
            'max_output_tokens': 512,  # Máximo 512 tokens (más corto)
        }

        # Inicializar Vector DB Manager
        self.vector_db = VectorDBManager()
        self.top_k = top_k
        self.similarity_threshold = similarity_threshold

        logger.info("RAG Pipeline inicializado correctamente")

    def retrieve_context(self, query: str) -> tuple[List[Dict], str]:
        """Recupera contexto relevante de la base de datos vectorial"""
        try:
            # Buscar documentos relevantes
            results = self.vector_db.query(
                query_text=query,
                top_k=self.top_k,
                similarity_threshold=self.similarity_threshold
            )

            if not results:
                logger.warning(f"No se encontró contexto para: {query}")
                return [], ""

            # Construir contexto unificado
            context_parts = []
            for i, result in enumerate(results, 1):
                source = result['metadata'].get('source', 'Desconocido')
                similarity = result['similarity']
                text = result['text']

                context_part = f"""
[Fuente {i}: {source} - Relevancia: {similarity:.2%}]
{text}
"""
                context_parts.append(context_part)

            full_context = "\n".join(context_parts)

            logger.info(f"Contexto recuperado: {len(results)} fragmentos")
            return results, full_context

        except Exception as e:
            logger.error(f"Error recuperando contexto: {str(e)}")
            return [], ""

    def generate_response(
        self,
        query: str,
        context: str,
        use_context: bool = True
    ) -> str:
        """Genera respuesta usando Gemini 2.5 Flash"""
        try:
            if use_context and context:
                # Prompt con contexto RAG
                prompt = f"""Eres un asistente médico virtual. Responde basándote SOLO en el contexto proporcionado.

REGLAS:
- Respuesta corta (máximo 2-3 párrafos)
- Si no está en el contexto, di: "No tengo esa información"
- No inventes datos médicos
- Siempre añade: "⚠️ Consulta a un profesional de salud"
- Sé conversacional y natural

CONTEXTO:
{context}

PREGUNTA: {query}

RESPUESTA:"""

            else:
                # Prompt sin contexto (fallback)
                prompt = f"""El usuario preguntó: "{query}"

No tienes información sobre esto en tu base de conocimiento.

Responde en 2-3 líneas de forma natural y amable:
- Di que no tienes esa información específica
- Sugiere reformular la pregunta o consultar un médico
- Menciona que puedes ayudar con medicamentos comunes o primeros auxilios

Respuesta corta en español:"""

            # Generar respuesta con Gemini
            logger.info("Generando respuesta con Gemini 2.5 Flash...")

            response = self.model.generate_content(
                prompt,
                generation_config=self.generation_config
            )

            if response and response.text:
                generated_text = response.text.strip()
                logger.info(f"Respuesta generada: {len(generated_text)} caracteres")
                return generated_text
            else:
                logger.warning("Gemini no devolvió respuesta")
                return "Lo siento, no pude generar una respuesta en este momento."

        except Exception as e:
            logger.error(f"Error generando respuesta: {str(e)}")
            return f"Error al generar respuesta: {str(e)}"

    def query(self, user_query: str) -> Dict:
        """
        Método principal: Ejecuta el pipeline RAG completo
        Retrieval -> Augmentation -> Generation
        """
        try:
            logger.info(f"\n{'='*60}")
            logger.info(f"Nueva consulta RAG: {user_query}")
            logger.info(f"{'='*60}")

            # PASO 1: Retrieval - Recuperar contexto
            retrieved_docs, context = self.retrieve_context(user_query)

            # PASO 2: Augmentation - Verificar si hay contexto suficiente
            has_context = len(retrieved_docs) > 0 and context.strip() != ""

            # PASO 3: Generation - Generar respuesta
            response = self.generate_response(
                query=user_query,
                context=context,
                use_context=has_context
            )

            # Preparar resultado completo
            result = {
                'query': user_query,
                'response': response,
                'has_context': has_context,
                'retrieved_documents_count': len(retrieved_docs),
                'retrieved_documents': [
                    {
                        'source': doc['metadata'].get('source', 'N/A'),
                        'similarity': doc['similarity'],
                        'preview': doc['text'][:200] + '...'
                    }
                    for doc in retrieved_docs
                ],
                'context_used': context if has_context else None
            }

            logger.info(f"Pipeline RAG completado - Contexto: {has_context}")
            logger.info(f"{'='*60}\n")

            return result

        except Exception as e:
            logger.error(f"Error en pipeline RAG: {str(e)}")
            return {
                'query': user_query,
                'response': "Lo siento, ocurrió un error al procesar tu consulta.",
                'has_context': False,
                'retrieved_documents_count': 0,
                'retrieved_documents': [],
                'error': str(e)
            }


def main():
    """Función principal para probar el pipeline RAG"""
    logger.info("=== Probando Pipeline RAG con Gemini 2.5 Flash ===\n")

    try:
        # Inicializar pipeline
        rag = RAGPipeline(top_k=3, similarity_threshold=0.5)

        # Consultas de prueba
        test_queries = [
            "¿Cuál es la dosis recomendada de paracetamol para adultos?",
            "¿Cómo se trata la fiebre en niños?",
            "¿Qué efectos secundarios tiene el ibuprofeno?",
            "¿Qué hacer en caso de una quemadura leve?",
            "Háblame sobre la diabetes"  # Query sin contexto probable
        ]

        for query in test_queries:
            print("\n" + "="*80)
            print(f"PREGUNTA: {query}")
            print("="*80)

            # Ejecutar RAG pipeline
            result = rag.query(query)

            # Mostrar resultados
            print(f"\n📊 CONTEXTO ENCONTRADO: {'✓ Sí' if result['has_context'] else '✗ No'}")
            print(f"📚 DOCUMENTOS RECUPERADOS: {result['retrieved_documents_count']}")

            if result['retrieved_documents']:
                print("\n📄 FUENTES:")
                for i, doc in enumerate(result['retrieved_documents'], 1):
                    print(f"  {i}. {doc['source']} (similitud: {doc['similarity']:.2%})")

            print(f"\n🤖 RESPUESTA DE GEMINI:\n")
            print(result['response'])
            print("\n" + "="*80)

    except Exception as e:
        logger.error(f"Error en main: {str(e)}")


if __name__ == "__main__":
    main()
