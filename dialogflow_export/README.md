# Asistente Médico Virtual - Dialogflow ES Export

Este directorio contiene la exportación de un agente de Dialogflow ES para un asistente médico virtual.

## Estructura del Proyecto

```
dialogflow_export/
├── agent.json                          # Configuración del agente
├── package.json                        # Versión del paquete
├── intents/                           # Definiciones de intents
│   ├── Default Welcome Intent.json
│   ├── Default Welcome Intent_usersays_es.json
│   ├── consulta.medicamento.json
│   ├── consulta.medicamento_usersays_es.json
│   ├── consulta.dosis.json
│   ├── consulta.dosis_usersays_es.json
│   ├── consulta.efectos.secundarios.json
│   ├── consulta.efectos.secundarios_usersays_es.json
│   ├── primeros.auxilios.quemadura.json
│   ├── primeros.auxilios.quemadura_usersays_es.json
│   ├── primeros.auxilios.herida.json
│   ├── primeros.auxilios.herida_usersays_es.json
│   ├── sintoma.fiebre.json
│   ├── sintoma.fiebre_usersays_es.json
│   ├── sintoma.dolor.json
│   ├── sintoma.dolor_usersays_es.json
│   ├── emergencia.detectar.json
│   ├── emergencia.detectar_usersays_es.json
│   ├── informacion.diabetes.json
│   └── informacion.diabetes_usersays_es.json
└── entities/                          # Definiciones de entidades
    ├── medicamento.json
    └── medicamento_entries_es.json
```

## Intents Incluidos

### 1. Default Welcome Intent
- **Acción**: `input.welcome`
- **Descripción**: Saludo inicial del asistente
- **Webhook**: Activado
- **Ejemplos**: "Hola", "Buenos días", "Buenas tardes"

### 2. consulta.medicamento
- **Acción**: `consulta.medicamento`
- **Descripción**: Consultas sobre medicamentos específicos
- **Entidades**: @medicamento
- **Webhook**: Activado
- **Ejemplos**: 
  - "¿Qué es el paracetamol?"
  - "Para qué sirve la aspirina"
  - "Información sobre ibuprofeno"

### 3. consulta.dosis
- **Acción**: `consulta.dosis`
- **Descripción**: Consultas sobre dosificación de medicamentos
- **Entidades**: @medicamento
- **Webhook**: Activado
- **Ejemplos**:
  - "¿Cuál es la dosis de paracetamol?"
  - "¿Cuánto ibuprofeno debo tomar?"
  - "Dosis recomendada de amoxicilina"

### 4. consulta.efectos.secundarios
- **Acción**: `consulta.efectos.secundarios`
- **Descripción**: Consultas sobre efectos secundarios
- **Entidades**: @medicamento
- **Webhook**: Activado
- **Ejemplos**:
  - "¿Qué efectos secundarios tiene el paracetamol?"
  - "Efectos adversos de la aspirina"
  - "¿Es peligroso tomar diclofenaco?"

### 5. primeros.auxilios.quemadura
- **Acción**: `primeros.auxilios.quemadura`
- **Descripción**: Instrucciones de primeros auxilios para quemaduras
- **Webhook**: Activado
- **Ejemplos**:
  - "Me quemé"
  - "Primeros auxilios para quemaduras"
  - "Me quemé con agua caliente"

### 6. primeros.auxilios.herida
- **Acción**: `primeros.auxilios.herida`
- **Descripción**: Instrucciones de primeros auxilios para heridas
- **Webhook**: Activado
- **Ejemplos**:
  - "Me corté"
  - "Tengo una herida"
  - "Cómo curar una herida"

### 7. sintoma.fiebre
- **Acción**: `sintoma.fiebre`
- **Descripción**: Consultas sobre síntomas de fiebre
- **Entidades**: @sys.number (temperatura)
- **Webhook**: Activado
- **Ejemplos**:
  - "Tengo fiebre"
  - "Tengo 38 de temperatura"
  - "Cómo bajar la fiebre"

### 8. sintoma.dolor
- **Acción**: `sintoma.dolor`
- **Descripción**: Consultas sobre dolores corporales
- **Entidades**: @sys.any (parte del cuerpo)
- **Webhook**: Activado
- **Ejemplos**:
  - "Me duele la cabeza"
  - "Tengo dolor de estómago"
  - "Dolor en la espalda"

### 9. emergencia.detectar
- **Acción**: `emergencia.detectar`
- **Descripción**: Detección de situaciones de emergencia
- **Prioridad**: Alta (1000000)
- **Webhook**: Activado
- **Ejemplos**:
  - "Necesito ayuda urgente"
  - "Es una emergencia"
  - "No puedo respirar"
  - "Dolor muy fuerte en el pecho"

### 10. informacion.diabetes
- **Acción**: `informacion.diabetes`
- **Descripción**: Información sobre diabetes y su manejo
- **Webhook**: Activado
- **Ejemplos**:
  - "¿Qué es la diabetes?"
  - "Cómo controlar la diabetes"
  - "Síntomas de diabetes"

## Entidades

### @medicamento
Entidad personalizada con expansión automática que incluye medicamentos comunes:
- Paracetamol (acetaminofén, tylenol, panadol)
- Ibuprofeno (advil, motrin, nurofen)
- Aspirina (ácido acetilsalicílico, AAS)
- Amoxicilina
- Omeprazol (prilosec, losec)
- Diclofenaco (voltaren)
- Loratadina (claritin)
- Metformina (glucofage)
- Atorvastatina (lipitor)
- Losartán (cozaar)
- Salbutamol (albuterol, ventolin)
- Prednisona
- Ciprofloxacino (cipro)
- Ranitidina (zantac)
- Naproxeno (aleve)

## Importación a Dialogflow

Para importar este agente en Dialogflow ES:

1. Comprimir el directorio `dialogflow_export` en un archivo ZIP
2. Ir a la consola de Dialogflow ES (https://dialogflow.cloud.google.com/)
3. Crear un nuevo agente o seleccionar uno existente
4. Ir a Configuración (ícono de engranaje)
5. Seleccionar la pestaña "Export and Import"
6. Hacer clic en "IMPORT FROM ZIP"
7. Seleccionar el archivo ZIP creado
8. Confirmar la importación

## Configuración del Webhook

Todos los intents tienen el webhook activado. Para configurar el webhook:

1. Ir a "Fulfillment" en la consola de Dialogflow
2. Activar "Webhook"
3. Ingresar la URL de tu webhook (por ejemplo, una Cloud Function o servidor externo)
4. Guardar los cambios

## Estructura de Respuesta del Webhook

El webhook debe responder con el siguiente formato JSON:

```json
{
  "fulfillmentText": "Respuesta en texto",
  "fulfillmentMessages": [
    {
      "text": {
        "text": ["Mensaje de respuesta"]
      }
    }
  ]
}
```

## Consideraciones Importantes

1. **Webhook Requerido**: Todos los intents están configurados para usar webhook, por lo que necesitarás implementar la lógica de respuesta en tu servidor.

2. **Emergencias**: El intent `emergencia.detectar` tiene prioridad alta para asegurar que las situaciones de emergencia se detecten primero.

3. **Contextos**: Los intents establecen contextos de seguimiento que pueden usarse para conversaciones multi-turno.

4. **Idioma**: Todo el contenido está en español (es).

5. **Disclaimer Médico**: Este asistente proporciona información general y no sustituye el consejo médico profesional. Incluye siempre un disclaimer apropiado en tus respuestas.

## Próximos Pasos

1. Implementar el webhook con la lógica de respuesta
2. Conectar a una base de datos de información médica
3. Agregar más intents según sea necesario
4. Implementar integración con servicios de emergencia (911/112)
5. Agregar soporte multiidioma si es necesario
6. Implementar analíticas y logging

## Licencia

Este proyecto es un ejemplo educativo para demostración de capacidades de Dialogflow ES.
