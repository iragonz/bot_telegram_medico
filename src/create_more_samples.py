"""
Script para crear más documentos de muestra
Añade información sobre primeros auxilios, diabetes, y más temas médicos
"""

from pathlib import Path

def create_primeros_auxilios():
    """Crea documento sobre primeros auxilios"""
    content = """GUÍA DE PRIMEROS AUXILIOS BÁSICOS

QUEMADURAS LEVES (Primer grado y segundo grado menor)

¿Qué hacer?
1. Enfriar la zona quemada inmediatamente con agua fría (no helada) durante 10-20 minutos
2. NO aplicar hielo directamente sobre la quemadura
3. NO reventar las ampollas si aparecen
4. Limpiar suavemente con agua y jabón neutro
5. Aplicar una crema o pomada antibiótica (opcional)
6. Cubrir con gasa estéril o vendaje no adhesivo
7. Tomar paracetamol o ibuprofeno para el dolor si es necesario

¿Cuándo acudir al médico?
- Si la quemadura es mayor que la palma de la mano
- Si afecta cara, manos, pies, genitales o articulaciones
- Si es una quemadura de tercer grado (piel blanca o carbonizada)
- Si hay signos de infección (enrojecimiento, pus, fiebre)
- En niños menores de 5 años o adultos mayores de 60 años

CORTADURAS Y HERIDAS

Tratamiento básico:
1. Lavar las manos antes de tocar la herida
2. Limpiar la herida con agua corriente durante 5 minutos
3. Aplicar presión directa con gasa estéril si hay sangrado
4. Una vez que deje de sangrar, aplicar antiséptico (alcohol, agua oxigenada o yodo)
5. Cubrir con vendaje estéril
6. Cambiar el vendaje diariamente
7. Vigilar signos de infección

¿Cuándo ir a urgencias?
- Sangrado que no se detiene después de 10 minutos de presión
- Herida profunda (más de 1 cm)
- Herida por mordedura de animal
- Herida contaminada con tierra o suciedad
- Si no está vacunado contra el tétanos

GOLPES Y MORETONES

Primeros auxilios:
1. Aplicar frío (hielo envuelto en tela) durante 15-20 minutos
2. Elevar la zona afectada si es posible
3. Descansar la zona golpeada
4. Puede tomar analgésicos como paracetamol o ibuprofeno
5. Evitar aspirina en las primeras 24 horas (aumenta sangrado)

¿Cuándo consultar?
- Dolor intenso que no mejora
- Deformidad visible (posible fractura)
- Incapacidad para mover la zona
- Moretón que crece rápidamente
- Golpe en la cabeza con mareo, vómito o confusión

PICADURAS DE INSECTOS

Tratamiento:
1. Retirar el aguijón si está visible (con pinzas, raspando)
2. Lavar con agua y jabón
3. Aplicar frío para reducir hinchazón
4. Crema de hidrocortisona o antihistamínico oral para la picazón
5. Elevar la zona si está hinchada

Signos de alarma (reacción alérgica):
- Dificultad para respirar
- Hinchazón de cara, lengua o garganta
- Urticaria generalizada
- Mareo o desmayo
→ LLAMAR AL 112 INMEDIATAMENTE

HEMORRAGIA NASAL

Pasos:
1. Sentarse e inclinar la cabeza ligeramente hacia adelante (NO hacia atrás)
2. Presionar la nariz (parte blanda) durante 10 minutos
3. Aplicar frío en el puente de la nariz
4. NO sonarse durante las siguientes horas
5. Evitar agacharse o hacer esfuerzos

¿Cuándo ir a urgencias?
- Sangrado que no se detiene en 20 minutos
- Sangrado después de un golpe fuerte en la cabeza
- Sangrados nasales frecuentes y abundantes

ATRAGANTAMIENTO

Maniobra de Heimlich (adultos conscientes):
1. Colocarse detrás de la persona
2. Cerrar el puño y colocarlo entre el ombligo y el esternón
3. Agarrar el puño con la otra mano
4. Realizar compresiones rápidas y hacia arriba
5. Repetir hasta que expulse el objeto o pierda el conocimiento

Si la persona está inconsciente: LLAMAR AL 112 y comenzar RCP

DESMAYO

Qué hacer:
1. Acostar a la persona boca arriba
2. Elevar las piernas por encima del nivel del corazón
3. Aflojar ropa ajustada
4. Ventilar la zona
5. NO dar de beber ni comer hasta que esté totalmente consciente
6. Si no recupera conciencia en 1-2 minutos: LLAMAR AL 112

IMPORTANTE: Estos son consejos de primeros auxilios básicos.
En caso de emergencia grave, siempre llame al 112.
Nunca reemplace la atención médica profesional con estos consejos.
"""

    output = Path("documents/primeros_auxilios.txt")
    with open(output, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"✓ Creado: {output}")
    return output


def create_diabetes_info():
    """Crea documento informativo sobre diabetes"""
    content = """INFORMACIÓN SOBRE DIABETES MELLITUS

¿QUÉ ES LA DIABETES?

La diabetes es una enfermedad crónica que afecta la forma en que el cuerpo procesa la glucosa (azúcar) en sangre.

Tipos principales:
- Diabetes tipo 1: El cuerpo no produce insulina
- Diabetes tipo 2: El cuerpo no usa bien la insulina (resistencia a la insulina)
- Diabetes gestacional: Ocurre durante el embarazo

SÍNTOMAS COMUNES

Señales de alerta:
- Sed excesiva
- Orinar con frecuencia
- Hambre constante
- Pérdida de peso inexplicable
- Fatiga
- Visión borrosa
- Heridas que tardan en sanar
- Infecciones frecuentes

CONTROL DE LA DIABETES

Medicamentos comunes:
- Metformina: Reduce producción de glucosa en el hígado
  Dosis típica: 500-2000 mg al día
  Tomar con alimentos para evitar molestias estomacales

- Insulina: Para diabetes tipo 1 y algunos casos de tipo 2
  Diferentes tipos: acción rápida, intermedia, prolongada
  Debe refrigerarse y administrarse según prescripción médica

MONITOREO DE GLUCOSA

Niveles normales:
- En ayunas: 70-100 mg/dL
- Después de comer (2 horas): menos de 140 mg/dL
- HbA1c (promedio 3 meses): menos de 5.7%

Valores en diabetes:
- En ayunas: 126 mg/dL o más
- HbA1c: 6.5% o más

HIPOGLUCEMIA (Azúcar baja)

Síntomas:
- Temblor
- Sudoración
- Mareo
- Confusión
- Hambre súbita
- Palpitaciones

Tratamiento inmediato:
1. Consumir 15 gramos de carbohidratos de acción rápida:
   - 3-4 tabletas de glucosa
   - 120 ml de jugo de frutas
   - 1 cucharada de azúcar o miel
2. Esperar 15 minutos
3. Volver a medir glucosa
4. Si sigue baja, repetir
5. Una vez normalizada, comer algo con proteína

HIPERGLUCEMIA (Azúcar alta)

Síntomas:
- Mucha sed
- Orinar frecuentemente
- Visión borrosa
- Cansancio
- Dolor de cabeza

Qué hacer:
- Beber mucha agua
- Hacer ejercicio ligero (si no hay cetonas)
- Tomar medicación según prescripción
- Controlar glucosa cada 2-4 horas
- Llamar al médico si persiste o empeora

ALIMENTACIÓN

Recomendaciones:
- Carbohidratos complejos (integrales)
- Proteínas magras (pollo, pescado, legumbres)
- Grasas saludables (aguacate, frutos secos, aceite de oliva)
- Mucha fibra (verduras, frutas con piel)
- Limitar azúcares simples y procesados
- Controlar porciones
- Comer a horarios regulares

EJERCICIO

Beneficios:
- Mejora sensibilidad a la insulina
- Ayuda a controlar peso
- Reduce glucosa en sangre
- Mejora salud cardiovascular

Recomendaciones:
- 150 minutos de ejercicio moderado por semana
- Combinar ejercicio aeróbico y de fuerza
- Medir glucosa antes y después del ejercicio
- Llevar carbohidratos de acción rápida por si baja el azúcar

COMPLICACIONES A LARGO PLAZO

Sin control adecuado:
- Problemas de riñón (nefropatía)
- Daño en nervios (neuropatía)
- Problemas de visión (retinopatía)
- Enfermedades cardiovasculares
- Problemas en los pies
- Problemas dentales

Prevención:
- Control estricto de glucosa
- Revisiones médicas regulares
- Exámenes de vista anuales
- Cuidado de los pies
- Control de presión arterial y colesterol

IMPORTANTE:
Esta información es educativa. El tratamiento de la diabetes debe ser
supervisado por un médico. No modifiques tu medicación sin consultar
con tu equipo médico.

Emergencias - llamar al 112 si:
- Glucosa muy alta (más de 400 mg/dL) con vómitos
- Hipoglucemia grave (inconsciente o convulsiones)
- Signos de cetoacidosis (aliento con olor frutal, confusión, respiración rápida)
"""

    output = Path("documents/diabetes_informacion.txt")
    with open(output, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"✓ Creado: {output}")
    return output


def create_sintomas_comunes():
    """Crea documento sobre síntomas comunes"""
    content = """GUÍA DE SÍNTOMAS COMUNES Y TRATAMIENTO

FIEBRE

Definición: Temperatura corporal mayor a 38°C (100.4°F)

Causas comunes:
- Infecciones virales (gripe, resfriado)
- Infecciones bacterianas
- Vacunas recientes
- Insolación

Tratamiento:
- Paracetamol 500-1000 mg cada 6-8 horas (adultos)
- Ibuprofeno 400-600 mg cada 6-8 horas (alternativa)
- Beber muchos líquidos
- Descansar
- Ropa ligera
- Baños de agua tibia (NO fría)

¿Cuándo consultar?
- Fiebre mayor a 39.4°C que no baja con medicación
- Dura más de 3 días
- Acompañada de rigidez de cuello, confusión o dificultad para respirar
- En bebés menores de 3 meses

DOLOR DE CABEZA

Tipos comunes:
- Tensional: presión en ambos lados, como una banda
- Migraña: pulsátil, un lado, con náuseas y sensibilidad a luz
- Sinusitis: dolor facial, congestión nasal

Tratamiento general:
- Paracetamol 500-1000 mg
- Ibuprofeno 400 mg
- Descansar en lugar oscuro y silencioso
- Aplicar compresas frías en frente
- Masaje suave en cuello y sienes
- Hidratación adecuada
- Evitar cafeína y alcohol

Señales de alarma (ir a urgencias):
- Dolor de cabeza "el peor de mi vida"
- Con fiebre alta y rigidez de cuello
- Después de golpe en la cabeza
- Con visión doble o dificultad para hablar
- Pérdida de conciencia

TOS

Tipos:
- Seca: sin flema, irritativa
- Productiva: con mucosidad

Tratamiento:
Tos seca:
- Miel (1 cucharada)
- Caramelos de menta
- Humidificador
- Evitar irritantes (humo, polvo)

Tos productiva:
- Beber muchos líquidos
- Vapor de agua (inhalaciones)
- Expectorantes si prescribe el médico
- NO suprimir la tos (ayuda a expulsar mucosidad)

¿Cuándo consultar?
- Tos que dura más de 3 semanas
- Con sangre
- Con fiebre alta persistente
- Dificultad para respirar
- Dolor en pecho

DOLOR DE GARGANTA

Causas:
- Viral (mayoría): resfriado, gripe
- Bacteriana: faringitis estreptocócica
- Irritación: humo, gritos

Tratamiento:
- Gárgaras con agua tibia y sal (1 cucharadita en vaso)
- Paracetamol o ibuprofeno para dolor
- Pastillas para chupar
- Miel
- Beber líquidos tibios
- Descanso vocal

¿Cuándo necesitas antibiótico?
- Solo si es bacteriana (lo determina el médico)
- Síntomas: fiebre alta, placas blancas en garganta, ganglios muy inflamados

NÁUSEAS Y VÓMITOS

Causas comunes:
- Gastroenteritis viral
- Intoxicación alimentaria
- Mareo por movimiento
- Embarazo
- Medicamentos

Tratamiento:
1. Primeras horas: no comer ni beber
2. Después de 30-60 min sin vómito: sorbos pequeños de agua
3. Líquidos claros: agua, caldo, bebidas deportivas
4. Dieta blanda: arroz, plátano, manzana, tostadas
5. Evitar: lácteos, grasas, picantes, alcohol

Medicamentos:
- Metoclopramida (con receta)
- Domperidona (con receta)
- Jengibre natural

Signos de deshidratación (ir al médico):
- Orina oscura o muy poca cantidad
- Boca seca
- Mareo al ponerse de pie
- Confusión
- Vómitos que no cedan en 24 horas

DIARREA

Tratamiento:
- Hidratación: suero oral, agua, caldo
- Dieta BRAT: Bananas, Rice (arroz), Applesauce (compota manzana), Toast (tostadas)
- Probióticos
- Evitar: lácteos, grasas, cafeína, alcohol

NO tomar antidiarreicos si:
- Hay sangre en heces
- Fiebre alta
- Primeras 24 horas (dejar que el cuerpo elimine toxinas)

¿Cuándo consultar?
- Diarrea severa más de 3 días
- Sangre o moco en heces
- Fiebre mayor a 39°C
- Dolor abdominal intenso
- Signos de deshidratación

DOLOR ABDOMINAL

Posibles causas:
- Indigestión
- Gases
- Estreñimiento
- Gastroenteritis
- Menstruación

Tratamiento general:
- Calor local (bolsa de agua tibia)
- Dieta ligera
- Evitar alimentos que causan gases
- Té de manzanilla o menta
- Analgésicos suaves (paracetamol)

Señales de alarma (urgencias):
- Dolor intenso y súbito
- Dolor en parte baja derecha (apendicitis)
- Con vómitos persistentes
- Abdomen duro como tabla
- Fiebre alta
- Embarazo y dolor abdominal

RECORDATORIO IMPORTANTE:
Estos son consejos generales para síntomas leves y comunes.
Siempre consulte a un profesional de la salud si:
- Los síntomas empeoran
- No mejoran en 2-3 días
- Aparecen señales de alarma
- Tiene condiciones médicas preexistentes
"""

    output = Path("documents/sintomas_comunes.txt")
    with open(output, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"✓ Creado: {output}")
    return output


def main():
    print("="*60)
    print("Creando documentos médicos adicionales")
    print("="*60)

    docs_created = []

    print("\n1. Creando guía de primeros auxilios...")
    docs_created.append(create_primeros_auxilios())

    print("\n2. Creando información sobre diabetes...")
    docs_created.append(create_diabetes_info())

    print("\n3. Creando guía de síntomas comunes...")
    docs_created.append(create_sintomas_comunes())

    print("\n" + "="*60)
    print(f"✓ {len(docs_created)} documentos creados")
    print("="*60)

    print("\nArchivos creados:")
    for doc in docs_created:
        size_kb = doc.stat().st_size / 1024
        print(f"  - {doc.name} ({size_kb:.1f} KB)")

    print("\n📝 PRÓXIMOS PASOS:")
    print("1. Procesar con OCR: python src/ocr_processor.py")
    print("2. Ingestar a ChromaDB: python src/vector_db_ingestion.py")
    print("3. Probar RAG: python src/rag_pipeline.py")


if __name__ == "__main__":
    main()
