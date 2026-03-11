"""
Webhook Server para Dialogflow ES
Maneja las peticiones de Dialogflow y genera respuestas dinámicas usando RAG
"""

import os
import logging
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

from rag_pipeline import RAGPipeline

# Cargar variables de entorno
load_dotenv()

# Configurar logging (con encoding utf-8 para Windows)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/webhook.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Crear aplicación Flask
app = Flask(__name__)
CORS(app)

# Inicializar RAG Pipeline
logger.info("Inicializando RAG Pipeline para webhook...")
rag_pipeline = RAGPipeline(
    top_k=int(os.getenv('TOP_K_RESULTS', 5)),
    similarity_threshold=float(os.getenv('SIMILARITY_THRESHOLD', 0.3))
)


def extract_parameters(req: dict) -> dict:
    """Extrae parámetros de la petición de Dialogflow"""
    try:
        query_result = req.get('queryResult', {})

        return {
            'query_text': query_result.get('queryText', ''),
            'intent': query_result.get('intent', {}).get('displayName', ''),
            'parameters': query_result.get('parameters', {}),
            'session': req.get('session', ''),
            'language_code': query_result.get('languageCode', 'es')
        }
    except Exception as e:
        logger.error(f"Error extrayendo parámetros: {str(e)}")
        return {}


def create_dialogflow_response(fulfillment_text: str, metadata: dict = None) -> dict:
    """Crea una respuesta formateada para Dialogflow"""
    response = {
        'fulfillmentText': fulfillment_text,
        'source': 'webhook-rag-medical-assistant'
    }

    # Añadir metadata opcional
    if metadata:
        response['payload'] = {
            'metadata': metadata
        }

    return response


def handle_medical_query(query: str, parameters: dict) -> dict:
    """Maneja consultas médicas usando RAG"""
    try:
        logger.info(f"Procesando consulta médica: {query}")

        # Ejecutar pipeline RAG
        rag_result = rag_pipeline.query(query)

        # Preparar metadata
        metadata = {
            'has_context': rag_result['has_context'],
            'sources_count': rag_result['retrieved_documents_count'],
            'timestamp': datetime.now().isoformat()
        }

        # Si hay fuentes, añadirlas a la metadata
        if rag_result['retrieved_documents']:
            metadata['sources'] = [
                doc['source'] for doc in rag_result['retrieved_documents']
            ]

        response_text = rag_result['response']

        # Si no hay contexto, añadir sugerencia
        if not rag_result['has_context']:
            response_text += "\n\n💡 Puedo ayudarte con información sobre medicamentos comunes, primeros auxilios y síntomas básicos."

        return create_dialogflow_response(response_text, metadata)

    except Exception as e:
        logger.error(f"Error en consulta médica: {str(e)}")
        return create_dialogflow_response(
            "Lo siento, hubo un problema al procesar tu consulta. Por favor, intenta de nuevo.",
            {'error': str(e)}
        )


def handle_greeting() -> dict:
    """Maneja el saludo inicial"""
    greeting_text = """¡Hola! 👋 Soy tu asistente médico virtual.

Puedo ayudarte con:
• Información sobre medicamentos comunes
• Primeros auxilios básicos
• Síntomas y tratamientos generales
• Dosis y administración de medicamentos

⚠️ Recuerda: Soy un asistente informativo. Para diagnósticos y tratamientos específicos, consulta siempre con un profesional de la salud.

¿En qué puedo ayudarte hoy?"""

    return create_dialogflow_response(greeting_text)


def handle_fallback() -> dict:
    """Maneja cuando no se entiende la intención"""
    fallback_text = """Lo siento, no entendí bien tu pregunta.

Puedes preguntarme sobre:
• "¿Cuál es la dosis de paracetamol?"
• "¿Cómo tratar una fiebre?"
• "¿Qué hacer en caso de quemadura?"
• "Información sobre ibuprofeno"

¿Puedes reformular tu pregunta?"""

    return create_dialogflow_response(fallback_text)


def handle_medication_info(parameters: dict) -> dict:
    """Maneja consultas específicas sobre medicamentos"""
    medication = parameters.get('medicamento', '')

    if medication:
        query = f"Información sobre {medication}: dosis, administración y efectos secundarios"
    else:
        query = "Información general sobre medicamentos comunes"

    return handle_medical_query(query, parameters)


def handle_symptoms(parameters: dict) -> dict:
    """Maneja consultas sobre síntomas"""
    symptom = parameters.get('sintoma', '')

    if symptom:
        query = f"¿Cómo tratar {symptom}? ¿Qué causas tiene?"
    else:
        query = "Información sobre síntomas comunes y su tratamiento"

    return handle_medical_query(query, parameters)


def handle_first_aid(parameters: dict) -> dict:
    """Maneja consultas sobre primeros auxilios"""
    situation = parameters.get('situacion', '')

    if situation:
        query = f"Primeros auxilios para {situation}"
    else:
        query = "Guía básica de primeros auxilios"

    return handle_medical_query(query, parameters)


def handle_interactions(parameters: dict) -> dict:
    """Maneja consultas sobre interacciones entre medicamentos"""
    med1 = parameters.get('medicamento1', '')
    med2 = parameters.get('medicamento2', '')

    if med1 and med2:
        query = f"Interacciones entre {med1} y {med2}. Contraindicaciones y precauciones"
    elif med1:
        query = f"Interacciones y contraindicaciones de {med1}"
    else:
        query = "Interacciones comunes entre medicamentos"

    return handle_medical_query(query, parameters)


def handle_storage(parameters: dict) -> dict:
    """Maneja consultas sobre almacenamiento de medicamentos"""
    medication = parameters.get('medicamento', '')

    if medication:
        query = f"Como almacenar y conservar {medication}. Temperatura y condiciones"
    else:
        query = "Como almacenar medicamentos correctamente"

    return handle_medical_query(query, parameters)


def handle_contact(parameters: dict) -> dict:
    """Maneja consultas de contacto con profesionales"""
    codigo_postal = parameters.get('codigo_postal', '')

    response_text = """Para contactar con un profesional de salud:

- Emergencias: 112
- Salud 24h: 061
- Consulta tu centro de salud mas cercano"""

    if codigo_postal:
        response_text += f"\n\nCodigo postal detectado: {codigo_postal}. Consulta el buscador de centros de salud de tu comunidad autonoma."

    response_text += "\n\nRecuerda: ante una emergencia, llama siempre al 112."

    return create_dialogflow_response(response_text)


def handle_followup_yes(parameters: dict) -> dict:
    """Maneja follow-up afirmativo - da mas informacion"""
    return handle_medical_query("Dame mas detalles e informacion adicional", parameters)


def handle_followup_no(parameters: dict = None) -> dict:
    """Maneja follow-up negativo"""
    return create_dialogflow_response(
        "De acuerdo. Si tienes otra pregunta, no dudes en hacerla."
    )


# Mapeo de intenciones a handlers
INTENT_HANDLERS = {
    'Default Welcome Intent': handle_greeting,
    'Default Fallback Intent': handle_fallback,
    'consulta.medicamento': handle_medication_info,
    'consulta.sintomas': handle_symptoms,
    'consulta.primeros.auxilios': handle_first_aid,
    'consulta.dosis': handle_medication_info,
    'consulta.efectos.secundarios': handle_medication_info,
    'consulta.interacciones': handle_interactions,
    'consulta.almacenamiento': handle_storage,
    'consulta.contacto.profesional': handle_contact,
    'consulta.medicamento - si': handle_followup_yes,
    'consulta.medicamento - no': handle_followup_no,
    'emergencia.detectar': handle_first_aid,
    'informacion.diabetes': handle_medication_info,
    'sintoma.fiebre': handle_symptoms,
    'sintoma.dolor': handle_symptoms,
    'primeros.auxilios.quemadura': handle_first_aid,
    'primeros.auxilios.herida': handle_first_aid,
}


@app.route('/webhook', methods=['POST'])
def webhook():
    """Endpoint principal del webhook"""
    try:
        # Obtener datos de la petición
        req = request.get_json(silent=True, force=True)

        logger.info(f"Petición recibida: {req.get('queryResult', {}).get('queryText', 'N/A')}")

        # Extraer parámetros
        params = extract_parameters(req)

        intent = params.get('intent', 'Default Fallback Intent')
        query_text = params.get('query_text', '')
        parameters = params.get('parameters', {})

        logger.info(f"Intent detectado: {intent}")

        # Buscar handler específico para la intención
        handler = INTENT_HANDLERS.get(intent)

        if handler:
            # Handlers sin parametros
            no_param_handlers = [handle_greeting, handle_fallback, handle_followup_no]
            if handler in no_param_handlers:
                response = handler()
            else:
                response = handler(parameters)
        else:
            # Si no hay handler específico, usar RAG general
            response = handle_medical_query(query_text, parameters)

        logger.info(f"Respuesta generada exitosamente")

        return jsonify(response)

    except Exception as e:
        logger.error(f"Error en webhook: {str(e)}", exc_info=True)
        return jsonify(
            create_dialogflow_response(
                "Lo siento, ocurrió un error. Por favor, intenta de nuevo."
            )
        ), 500


@app.route('/health', methods=['GET'])
def health_check():
    """Endpoint de health check"""
    return jsonify({
        'status': 'healthy',
        'service': 'medical-assistant-webhook',
        'timestamp': datetime.now().isoformat(),
        'rag_initialized': rag_pipeline is not None
    }), 200


@app.route('/test-rag', methods=['POST'])
def test_rag():
    """Endpoint de prueba del RAG (sin Dialogflow)"""
    try:
        data = request.get_json()
        query = data.get('query', '')

        if not query:
            return jsonify({'error': 'Query requerida'}), 400

        result = rag_pipeline.query(query)

        return jsonify({
            'success': True,
            'result': result
        }), 200

    except Exception as e:
        logger.error(f"Error en test RAG: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    port = int(os.getenv('WEBHOOK_PORT', 5000))

    logger.info(f"""
{'='*60}
Webhook Server iniciado
Puerto: {port}
RAG Pipeline: {'✓ Activo' if rag_pipeline else '✗ Error'}
Endpoints:
  - POST /webhook (Dialogflow)
  - GET  /health (Health check)
  - POST /test-rag (Test RAG directo)
{'='*60}
""")

    app.run(
        host='0.0.0.0',
        port=port,
        debug=False  # Cambiar a True solo en desarrollo
    )
