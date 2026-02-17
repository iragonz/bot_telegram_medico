"""
Script de diagnóstico del RAG
Verifica por qué no se recuperan documentos
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

print("="*70)
print("DIAGNÓSTICO DEL SISTEMA RAG")
print("="*70)

# 1. Verificar ChromaDB
print("\n1. VERIFICANDO CHROMADB...")
print("-"*70)

try:
    import chromadb
    from chromadb.config import Settings

    client = chromadb.PersistentClient(
        path="./chroma_db",
        settings=Settings(anonymized_telemetry=False)
    )

    collection = client.get_collection(name="medical_knowledge")
    count = collection.count()

    print(f"✓ ChromaDB conectada")
    print(f"✓ Colección: medical_knowledge")
    print(f"✓ Total de chunks: {count}")

    # Obtener algunos documentos de muestra
    sample = collection.peek(limit=5)

    print(f"\n📄 Documentos de muestra:")
    for i, (doc, meta) in enumerate(zip(sample['documents'], sample['metadatas']), 1):
        print(f"\n  {i}. Fuente: {meta.get('source', 'N/A')}")
        print(f"     Chunk {meta.get('chunk_index', 0)}/{meta.get('total_chunks', 1)}")
        print(f"     Preview: {doc[:100]}...")

except Exception as e:
    print(f"✗ Error conectando a ChromaDB: {e}")
    sys.exit(1)

# 2. Verificar Embeddings
print("\n\n2. VERIFICANDO MODELO DE EMBEDDINGS...")
print("-"*70)

try:
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

    # Test embedding
    test_text = "¿Cuál es la dosis de paracetamol?"
    embedding = model.encode(test_text)

    print(f"✓ Modelo cargado correctamente")
    print(f"✓ Dimensiones del embedding: {len(embedding)}")
    print(f"✓ Test embedding generado para: '{test_text}'")

except Exception as e:
    print(f"✗ Error con embeddings: {e}")
    sys.exit(1)

# 3. Test de búsqueda con diferentes thresholds
print("\n\n3. PROBANDO BÚSQUEDAS CON DIFERENTES THRESHOLDS...")
print("-"*70)

test_queries = [
    "¿Cuál es la dosis de paracetamol?",
    "¿Qué hacer con una quemadura?",
    "Síntomas de diabetes",
    "¿Qué es el ibuprofeno?",
]

thresholds_to_test = [0.0, 0.3, 0.5, 0.7]

for query in test_queries:
    print(f"\n📝 Query: '{query}'")

    # Generar embedding
    query_embedding = model.encode(query).tolist()

    # Buscar con diferentes thresholds
    for threshold in thresholds_to_test:
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=3,
            include=['documents', 'metadatas', 'distances']
        )

        # Filtrar por threshold
        valid_results = []
        if results and results['distances']:
            for i, distance in enumerate(results['distances'][0]):
                similarity = 1 - distance
                if similarity >= threshold:
                    valid_results.append({
                        'similarity': similarity,
                        'distance': distance,
                        'source': results['metadatas'][0][i].get('source', 'N/A')
                    })

        print(f"  Threshold {threshold:.1f}: {len(valid_results)} resultados", end="")

        if valid_results:
            print(f" (mejor similitud: {valid_results[0]['similarity']:.3f})")
            print(f"    → Fuente: {valid_results[0]['source']}")
        else:
            print(" (ninguno)")

# 4. Verificar configuración actual
print("\n\n4. CONFIGURACIÓN ACTUAL...")
print("-"*70)

threshold = float(os.getenv('SIMILARITY_THRESHOLD', 0.7))
top_k = int(os.getenv('TOP_K_RESULTS', 3))

print(f"SIMILARITY_THRESHOLD = {threshold}")
print(f"TOP_K_RESULTS = {top_k}")

if threshold > 0.5:
    print(f"\n⚠️  ADVERTENCIA: Threshold {threshold} puede ser demasiado alto")
    print(f"   Recomendación: Cambiar a 0.3 en el archivo .env")

# 5. Búsqueda de ejemplo completa
print("\n\n5. BÚSQUEDA COMPLETA DE EJEMPLO...")
print("-"*70)

test_query = "¿Cuál es la dosis de paracetamol para adultos?"
print(f"Query: {test_query}\n")

query_embedding = model.encode(test_query).tolist()

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=5,
    include=['documents', 'metadatas', 'distances']
)

print(f"Documentos recuperados (sin filtro): {len(results['distances'][0])}\n")

for i in range(len(results['distances'][0])):
    distance = results['distances'][0][i]
    similarity = 1 - distance
    source = results['metadatas'][0][i].get('source', 'N/A')
    preview = results['documents'][0][i][:150]

    status = "✓ PASARÍA" if similarity >= threshold else "✗ RECHAZADO"

    print(f"{i+1}. {status}")
    print(f"   Similitud: {similarity:.3f} (distancia: {distance:.3f})")
    print(f"   Fuente: {source}")
    print(f"   Preview: {preview}...")
    print()

# 6. Recomendaciones
print("\n6. RECOMENDACIONES...")
print("-"*70)

if count < 10:
    print("⚠️  Tienes pocos documentos ({count} chunks)")
    print("   → Añade más documentos médicos en 'documents/'")
    print("   → Ejecuta: python src/create_more_samples.py")
    print("   → Luego: python src/ocr_processor.py")
    print("   → Luego: python src/vector_db_ingestion.py")

if threshold > 0.4:
    print(f"\n⚠️  Threshold muy alto ({threshold})")
    print(f"   → Edita .env y cambia:")
    print(f"     SIMILARITY_THRESHOLD=0.3")
    print(f"   → Luego reinicia el bot")

print("\n" + "="*70)
print("DIAGNÓSTICO COMPLETADO")
print("="*70)
