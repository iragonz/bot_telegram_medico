# Resumen de Intents - Asistente Médico Virtual

## Lista Completa de Intents

| # | Intent Name | Action | Entities | Priority | Webhook | Descripción |
|---|------------|--------|----------|----------|---------|-------------|
| 1 | Default Welcome Intent | input.welcome | - | 500000 | Sí | Saludo inicial del asistente |
| 2 | consulta.medicamento | consulta.medicamento | @medicamento | 500000 | Sí | Información general sobre medicamentos |
| 3 | consulta.dosis | consulta.dosis | @medicamento | 500000 | Sí | Dosificación de medicamentos |
| 4 | consulta.efectos.secundarios | consulta.efectos.secundarios | @medicamento | 500000 | Sí | Efectos adversos y contraindicaciones |
| 5 | primeros.auxilios.quemadura | primeros.auxilios.quemadura | - | 500000 | Sí | Instrucciones para quemaduras |
| 6 | primeros.auxilios.herida | primeros.auxilios.herida | - | 500000 | Sí | Instrucciones para heridas y cortes |
| 7 | sintoma.fiebre | sintoma.fiebre | @sys.number | 500000 | Sí | Manejo de fiebre |
| 8 | sintoma.dolor | sintoma.dolor | @sys.any | 500000 | Sí | Manejo de dolores corporales |
| 9 | emergencia.detectar | emergencia.detectar | - | 1000000 | Sí | Detección de emergencias médicas |
| 10 | informacion.diabetes | informacion.diabetes | - | 500000 | Sí | Información sobre diabetes |

## Estadísticas

- **Total de Intents**: 10
- **Intents con Webhook**: 10 (100%)
- **Intents con Entidades Personalizadas**: 3
- **Intents con Entidades del Sistema**: 2
- **Intents de Alta Prioridad**: 1 (emergencia.detectar)
- **Idioma**: Español (es)

## Frases de Entrenamiento por Intent

### 1. Default Welcome Intent (5 frases)
- "hola"
- "buenos días"
- "buenas tardes"
- "hola, necesito ayuda"
- "saludos"

### 2. consulta.medicamento (6 frases)
- "qué es el [paracetamol]"
- "para qué sirve la [aspirina]"
- "información sobre [ibuprofeno]"
- "cuéntame sobre el [amoxicilina]"
- "quiero saber sobre [omeprazol]"
- "qué hace el [diclofenaco]"

### 3. consulta.dosis (6 frases)
- "cuál es la dosis de [paracetamol]"
- "cuánto [ibuprofeno] debo tomar"
- "qué cantidad de [aspirina] puedo tomar"
- "dosis recomendada de [amoxicilina]"
- "cada cuánto tomo [omeprazol]"
- "cómo debo dosificar el [diclofenaco]"

### 4. consulta.efectos.secundarios (6 frases)
- "qué efectos secundarios tiene el [paracetamol]"
- "efectos adversos de la [aspirina]"
- "el [ibuprofeno] tiene efectos secundarios"
- "qué problemas puede causar la [amoxicilina]"
- "contraindicaciones del [omeprazol]"
- "es peligroso tomar [diclofenaco]"

### 5. primeros.auxilios.quemadura (6 frases)
- "me quemé"
- "qué hago si me quemo"
- "primeros auxilios para quemaduras"
- "tengo una quemadura"
- "me quemé con agua caliente"
- "cómo tratar una quemadura"

### 6. primeros.auxilios.herida (6 frases)
- "me corté"
- "tengo una herida"
- "qué hago con un corte"
- "primeros auxilios para heridas"
- "cómo curar una herida"
- "me hice un corte profundo"

### 7. sintoma.fiebre (6 frases)
- "tengo fiebre"
- "tengo [38] de temperatura"
- "me siento con calentura"
- "qué hago si tengo fiebre"
- "mi temperatura es [39] grados"
- "cómo bajar la fiebre"

### 8. sintoma.dolor (6 frases)
- "me duele la [cabeza]"
- "tengo dolor de [estómago]"
- "siento dolor en la [espalda]"
- "me duele mucho el [pecho]"
- "dolor en las [articulaciones]"
- "qué hago para el dolor de [garganta]"

### 9. emergencia.detectar (8 frases)
- "necesito ayuda urgente"
- "es una emergencia"
- "llama a una ambulancia"
- "no puedo respirar"
- "dolor muy fuerte en el pecho"
- "creo que es un infarto"
- "alguien se desmayó"
- "sangrado que no para"

### 10. informacion.diabetes (7 frases)
- "qué es la diabetes"
- "información sobre diabetes"
- "cómo controlar la diabetes"
- "síntomas de diabetes"
- "tengo diabetes tipo 2"
- "dieta para diabéticos"
- "niveles de glucosa"

## Contextos de Salida

Los siguientes intents establecen contextos para seguimiento:

- **consulta.medicamento** → `consulta-medicamento-followup` (2 turnos)
- **consulta.dosis** → `consulta-dosis-followup` (2 turnos)
- **consulta.efectos.secundarios** → `consulta-efectos-followup` (2 turnos)
- **primeros.auxilios.quemadura** → `primeros-auxilios-followup` (3 turnos)
- **primeros.auxilios.herida** → `primeros-auxilios-followup` (3 turnos)
- **sintoma.fiebre** → `sintoma-fiebre-followup` (2 turnos)
- **sintoma.dolor** → `sintoma-dolor-followup` (2 turnos)
- **emergencia.detectar** → `emergencia-activa` (5 turnos)
- **informacion.diabetes** → `informacion-diabetes-followup` (2 turnos)

## Entidad @medicamento

La entidad personalizada incluye 15 medicamentos con sus sinónimos:

1. **paracetamol** - acetaminofén, acetaminofeno, tylenol, panadol
2. **ibuprofeno** - advil, motrin, nurofen
3. **aspirina** - ácido acetilsalicílico, AAS, bayer
4. **amoxicilina** - amoxil, amoxicilina trihidratada
5. **omeprazol** - prilosec, losec
6. **diclofenaco** - voltaren, diclofenac
7. **loratadina** - claritin, loratadine
8. **metformina** - glucofage, metformin
9. **atorvastatina** - lipitor, atorvastatin
10. **losartán** - losartan, cozaar
11. **salbutamol** - albuterol, ventolin
12. **prednisona** - prednisone, deltasone
13. **ciprofloxacino** - ciprofloxacin, cipro
14. **ranitidina** - zantac, ranitidine
15. **naproxeno** - naproxen, aleve

## Flujos de Conversación Sugeridos

### Flujo 1: Consulta de Medicamento
1. Usuario: "Hola" → **Default Welcome Intent**
2. Bot: Saludo
3. Usuario: "Para qué sirve el paracetamol" → **consulta.medicamento**
4. Bot: Información del medicamento
5. Usuario: "Y cuál es la dosis" → **consulta.dosis** (usando contexto)
6. Bot: Información de dosificación

### Flujo 2: Emergencia
1. Usuario: "No puedo respirar" → **emergencia.detectar** (alta prioridad)
2. Bot: Respuesta de emergencia inmediata

### Flujo 3: Primeros Auxilios
1. Usuario: "Me quemé con agua caliente" → **primeros.auxilios.quemadura**
2. Bot: Instrucciones de primeros auxilios
3. Usuario: "Qué más debo hacer" → Seguimiento con contexto activo

### Flujo 4: Síntomas
1. Usuario: "Me duele la cabeza" → **sintoma.dolor**
2. Bot: Evaluación y recomendaciones
3. Usuario: "También tengo 38 de fiebre" → **sintoma.fiebre**
4. Bot: Evaluación combinada

## Notas de Implementación

### Webhook Requirements
Todos los intents requieren webhook. El webhook debe:
- Recibir solicitudes POST con el formato de Dialogflow
- Procesar los parámetros extraídos (medicamento, temperatura, parte_cuerpo)
- Consultar bases de datos médicas o APIs
- Devolver respuestas en formato JSON de Dialogflow

### Seguridad y Compliance
- Incluir disclaimers médicos en todas las respuestas
- Manejar emergencias con protocolos específicos
- No diagnosticar ni prescribir medicamentos
- Referir a profesionales médicos cuando sea apropiado

### Mejoras Futuras
- Agregar más intents para condiciones médicas específicas
- Implementar intents de seguimiento (follow-up intents)
- Agregar soporte para citas médicas
- Integrar con sistemas de historial médico
- Agregar más idiomas
- Implementar rich responses (tarjetas, imágenes)
