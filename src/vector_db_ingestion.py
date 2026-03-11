"""
Vector Database Ingestion - Sistema de ingesta a ChromaDB
Crea embeddings y almacena documentos para búsqueda semántica
"""

import os
import json
import logging
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime

import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Configurar logging (con encoding utf-8 para Windows)
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/vector_db.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class VectorDBManager:
    """Gestiona la base de datos vectorial con ChromaDB"""

    def __init__(
        self,
        db_path: str = "./chroma_db",
        collection_name: str = "medical_knowledge",
        model_name: str = "paraphrase-multilingual-MiniLM-L12-v2"
    ):
        self.db_path = db_path
        self.collection_name = collection_name

        # Inicializar ChromaDB
        logger.info(f"Inicializando ChromaDB en: {db_path}")
        self.client = chromadb.PersistentClient(
            path=db_path,
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )

        # Cargar modelo de embeddings multilingüe (soporta español)
        logger.info(f"Cargando modelo de embeddings: {model_name}")
        self.embedding_model = SentenceTransformer(model_name)

        # Obtener o crear colección
        try:
            self.collection = self.client.get_collection(name=collection_name)
            logger.info(f"Colección '{collection_name}' cargada - {self.collection.count()} documentos")
        except Exception:
            self.collection = self.client.create_collection(
                name=collection_name,
                metadata={"description": "Base de conocimiento médico", "hnsw:space": "cosine"}
            )
            logger.info(f"Colección '{collection_name}' creada")

    def create_embedding(self, text: str) -> List[float]:
        """Crea un embedding para un texto"""
        try:
            embedding = self.embedding_model.encode(text, convert_to_numpy=True)
            return embedding.tolist()
        except Exception as e:
            logger.error(f"Error creando embedding: {str(e)}")
            return []

    def chunk_text(self, text: str, chunk_size: int = 200, overlap: int = 50) -> List[str]:
        """Divide un texto largo en chunks con overlap"""
        words = text.split()
        chunks = []

        for i in range(0, len(words), chunk_size - overlap):
            chunk = ' '.join(words[i:i + chunk_size])
            if chunk.strip():
                chunks.append(chunk)

        logger.info(f"Texto dividido en {len(chunks)} chunks")
        return chunks

    def ingest_document(self, document: Dict) -> int:
        """Ingesta un documento procesado en la base de datos vectorial"""
        try:
            filename = document['filename']
            cleaned_text = document['cleaned_text']

            # Dividir en chunks si el texto es muy largo
            if len(cleaned_text.split()) > 500:
                chunks = self.chunk_text(cleaned_text)
            else:
                chunks = [cleaned_text]

            # Preparar datos para inserción
            ids = []
            embeddings = []
            documents = []
            metadatas = []

            for i, chunk in enumerate(chunks):
                # Crear embedding
                embedding = self.create_embedding(chunk)

                if not embedding:
                    logger.warning(f"No se pudo crear embedding para chunk {i}")
                    continue

                # Preparar ID único
                doc_id = f"{filename}_{i}_{datetime.now().timestamp()}"

                # Preparar metadata
                metadata = {
                    'source': filename,
                    'chunk_index': i,
                    'total_chunks': len(chunks),
                    'file_type': document['file_type'],
                    'processed_at': document['processed_at'],
                    'text_length': len(chunk),
                    'has_entities': len(document.get('entities', {})) > 0
                }

                # Añadir entidades a metadata si existen
                if document.get('entities'):
                    for entity_type, values in document['entities'].items():
                        metadata[f'entity_{entity_type}'] = ','.join(values[:5])  # Max 5

                ids.append(doc_id)
                embeddings.append(embedding)
                documents.append(chunk)
                metadatas.append(metadata)

            # Insertar en ChromaDB
            if ids:
                self.collection.add(
                    ids=ids,
                    embeddings=embeddings,
                    documents=documents,
                    metadatas=metadatas
                )

                logger.info(f"Documento '{filename}' ingested OK: {len(ids)} chunks")
                return len(ids)
            else:
                logger.warning(f"No se crearon chunks válidos para '{filename}'")
                return 0

        except Exception as e:
            logger.error(f"Error ingesting document '{document.get('filename', 'unknown')}': {str(e)}")
            return 0

    def ingest_all_processed_documents(self, processed_dir: str = "processed_documents") -> int:
        """Ingesta todos los documentos procesados"""
        processed_path = Path(processed_dir)

        if not processed_path.exists():
            logger.error(f"Directorio {processed_dir} no existe")
            return 0

        # Buscar archivos JSON procesados
        json_files = list(processed_path.glob("*_processed.json"))

        logger.info(f"Encontrados {len(json_files)} documentos procesados para ingestar")

        total_chunks = 0

        for json_file in json_files:
            try:
                # Cargar documento procesado
                with open(json_file, 'r', encoding='utf-8') as f:
                    document = json.load(f)

                # Ingestar
                chunks = self.ingest_document(document)
                total_chunks += chunks

            except Exception as e:
                logger.error(f"Error procesando {json_file}: {str(e)}")

        logger.info(f"\n{'='*60}")
        logger.info(f"Ingesta completada: {total_chunks} chunks de {len(json_files)} documentos")
        logger.info(f"Total en colección: {self.collection.count()} chunks")
        logger.info(f"{'='*60}\n")

        return total_chunks

    def query(
        self,
        query_text: str,
        top_k: int = 3,
        similarity_threshold: float = 0.0
    ) -> List[Dict]:
        """Realiza una búsqueda semántica en la base de datos"""
        try:
            # Crear embedding de la query
            query_embedding = self.create_embedding(query_text)

            if not query_embedding:
                logger.error("No se pudo crear embedding para la query")
                return []

            # Buscar en ChromaDB
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k,
                include=['documents', 'metadatas', 'distances']
            )

            # Procesar resultados
            processed_results = []

            if results and results['documents']:
                for i, doc in enumerate(results['documents'][0]):
                    distance = results['distances'][0][i] if results['distances'] else 1.0
                    similarity = 1 - distance  # Convertir distancia a similitud

                    # Filtrar por threshold
                    if similarity >= similarity_threshold:
                        processed_results.append({
                            'text': doc,
                            'metadata': results['metadatas'][0][i],
                            'similarity': similarity,
                            'distance': distance
                        })

            logger.info(f"Query: '{query_text[:50]}...' - {len(processed_results)} resultados")

            return processed_results

        except Exception as e:
            logger.error(f"Error en query: {str(e)}")
            return []

    def get_collection_stats(self) -> Dict:
        """Obtiene estadísticas de la colección"""
        try:
            count = self.collection.count()

            # Obtener algunos documentos de ejemplo
            sample = self.collection.peek(limit=5)

            stats = {
                'total_chunks': count,
                'collection_name': self.collection_name,
                'db_path': self.db_path,
                'sample_metadata': sample['metadatas'][:3] if sample['metadatas'] else []
            }

            return stats

        except Exception as e:
            logger.error(f"Error obteniendo estadísticas: {str(e)}")
            return {}

    def reset_collection(self):
        """Resetea la colección (útil para desarrollo)"""
        try:
            self.client.delete_collection(name=self.collection_name)
            logger.warning(f"Colección '{self.collection_name}' eliminada")

            self.collection = self.client.create_collection(
                name=self.collection_name,
                metadata={"description": "Base de conocimiento médico", "hnsw:space": "cosine"}
            )
            logger.info(f"Colección '{self.collection_name}' recreada")

        except Exception as e:
            logger.error(f"Error reseteando colección: {str(e)}")


def main():
    """Función principal para ejecutar la ingesta"""
    logger.info("=== Iniciando ingesta a base de datos vectorial ===")

    # Crear manager
    db_manager = VectorDBManager()

    # Mostrar estadísticas actuales
    stats = db_manager.get_collection_stats()
    logger.info(f"Estadísticas actuales: {json.dumps(stats, indent=2, ensure_ascii=False)}")

    # Preguntar si resetear (comentar en producción)
    # db_manager.reset_collection()

    # Ingestar documentos procesados
    total_chunks = db_manager.ingest_all_processed_documents()

    if total_chunks > 0:
        # Mostrar estadísticas finales
        final_stats = db_manager.get_collection_stats()
        logger.info(f"\nEstadísticas finales: {json.dumps(final_stats, indent=2, ensure_ascii=False)}")

        # Prueba de query
        logger.info("\n=== Prueba de búsqueda ===")
        test_queries = [
            "¿Cuál es la dosis de paracetamol?",
            "¿Cómo tratar la fiebre?",
            "Efectos secundarios de medicamentos"
        ]

        for query in test_queries:
            logger.info(f"\nQuery: {query}")
            results = db_manager.query(query, top_k=2)

            for i, result in enumerate(results, 1):
                logger.info(f"\nResultado {i} (similitud: {result['similarity']:.3f}):")
                logger.info(f"Fuente: {result['metadata'].get('source', 'N/A')}")
                logger.info(f"Texto: {result['text'][:200]}...")

    else:
        logger.warning("No se ingresaron documentos. Ejecuta primero ocr_processor.py")


if __name__ == "__main__":
    main()
