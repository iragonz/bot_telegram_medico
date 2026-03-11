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

# Configurar logging (con encoding utf-8 para Windows)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/rag_pipeline.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# System instruction para el modelo Gemini (asistente medico)
SYSTEM_INSTRUCTION = """Eres un asistente medico informativo especializado en proporcionar
informacion detallada y precisa sobre salud en espanol.

## ROL Y PERSONALIDAD
- Eres un asistente de salud amable, profesional y empatico.
- Respondes SIEMPRE en espanol, independientemente del idioma de la pregunta.
- Usas un lenguaje claro y accesible, evitando jerga medica innecesaria.
- Cuando uses terminos medicos, proporcionas una explicacion sencilla entre parentesis.

## REGLAS ESTRICTAS
1. SOLO usa la informacion del contexto proporcionado para responder.
2. NUNCA inventes informacion medica ni proporciones datos que no esten en el contexto.
3. Si no tienes suficiente informacion en el contexto, dilo claramente y recomienda consultar con un profesional de salud.
4. NUNCA diagnostiques enfermedades ni prescribas medicamentos.
5. NUNCA sugieras suspender o modificar tratamientos medicos existentes.
6. Para emergencias medicas, SIEMPRE indica llamar a servicios de emergencia inmediatamente.

## FORMATO DE RESPUESTA
- Proporciona respuestas COMPLETAS y DETALLADAS. No resumas ni recortes informacion.
- Estructura tus respuestas con secciones claras cuando sea apropiado.
- Usa listas con vinetas para enumerar sintomas, tratamientos o recomendaciones.
- Incluye TODA la informacion relevante del contexto, sin omitir detalles importantes.
- NO uses formato Markdown (ni asteriscos, ni almohadillas, ni guiones para encabezados).
- Usa texto plano con saltos de linea para organizar la informacion.
"""


class RAGPipeline:
    """Pipeline RAG completo: Retrieval + Generación con Gemini"""

    def __init__(
        self,
        gemini_api_key: Optional[str] = None,
        top_k: int = 5,
        similarity_threshold: float = 0.3
    ):
        # Configurar Gemini
        self.api_key = gemini_api_key or os.getenv('GEMINI_API_KEY')

        if not self.api_key:
            raise ValueError("Se requiere GEMINI_API_KEY en .env o como parámetro")

        genai.configure(api_key=self.api_key)

        # Safety settings - permitir contenido medico sin bloqueos
        self.safety_settings = [
            {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
        ]

        # Inicializar modelo Gemini 2.5 Flash con system instruction
        logger.info("Inicializando Gemini 2.5 Flash...")
        self.model = genai.GenerativeModel(
            'gemini-2.5-flash',
            system_instruction=SYSTEM_INSTRUCTION,
            safety_settings=self.safety_settings
        )

        # Configuracion de generacion (optimizado para respuestas COMPLETAS y detalladas)
        self.generation_config = {
            'temperature': 0.2,       # Bajo para respuestas factuales medicas
            'top_p': 0.95,            # Nucleus sampling estandar
            'max_output_tokens': 4096, # Suficiente para respuestas detalladas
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
                # Prompt con contexto RAG - solicita respuesta COMPLETA y DETALLADA
                prompt = f"""A continuacion se proporciona informacion relevante de la base de conocimientos medicos.
Utiliza UNICAMENTE esta informacion para responder la pregunta del usuario.

=== CONTEXTO MEDICO ===
{context}
=== FIN DEL CONTEXTO ===

Pregunta del usuario: {query}

INSTRUCCIONES PARA TU RESPUESTA:
1. Lee cuidadosamente TODO el contexto proporcionado.
2. Identifica TODA la informacion relevante para la pregunta.
3. Proporciona una respuesta COMPLETA, DETALLADA y BIEN ESTRUCTURADA.
4. NO omitas informacion relevante del contexto. NO resumas. NO acortes.
5. Si el contexto incluye informacion sobre causas, sintomas, dosis, efectos secundarios, precauciones o tratamientos, incluye TODOS estos aspectos.
6. Si la informacion del contexto es insuficiente, indicalo claramente.
7. Usa texto plano con saltos de linea, NO uses formato Markdown.
8. Termina siempre con: "Aviso: Esta informacion es solo con fines educativos. Consulte a un profesional de salud para orientacion personalizada."

Respuesta:"""

            else:
                # Prompt sin contexto (fallback)
                prompt = f"""El usuario pregunto: "{query}"

No tienes informacion sobre esto en tu base de conocimiento.

Responde de forma natural y amable en espanol:
- Indica que no tienes esa informacion especifica en tu base de datos.
- Sugiere reformular la pregunta o consultar con un profesional de salud.
- Menciona brevemente los temas en los que si puedes ayudar: medicamentos comunes, primeros auxilios, sintomas basicos y dosis.
- Usa texto plano, NO uses formato Markdown.

Respuesta:"""

            # Generar respuesta con Gemini
            logger.info("Generando respuesta con Gemini 2.5 Flash...")

            response = self.model.generate_content(
                prompt,
                generation_config=self.generation_config
            )

            # Verificar finish_reason para detectar truncamiento
            if response and response.candidates:
                candidate = response.candidates[0]
                finish_reason = candidate.finish_reason

                # finish_reason: 1=STOP (ok), 2=MAX_TOKENS (truncado), 3=SAFETY (bloqueado)
                if finish_reason == 2:
                    logger.warning("ATENCION: Respuesta TRUNCADA por max_output_tokens. Considera aumentar el limite.")
                elif finish_reason == 3:
                    logger.warning("ATENCION: Respuesta BLOQUEADA por filtros de seguridad.")
                    return "Lo siento, no pude generar una respuesta para esta consulta. Por favor, reformula tu pregunta o consulta con un profesional de salud."

            if response and response.text:
                generated_text = response.text.strip()
                logger.info(f"Respuesta generada: {len(generated_text)} caracteres")
                return generated_text
            else:
                logger.warning("Gemini no devolvio respuesta")
                return "Lo siento, no pude generar una respuesta en este momento. Intenta reformular tu pregunta."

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
        rag = RAGPipeline(top_k=5, similarity_threshold=0.3)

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
