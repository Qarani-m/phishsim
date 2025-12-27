"""
Enhanced RAG Engine with Improved Chunking and Context Retrieval
"""

import chromadb
import os
from typing import Dict, List, Optional
from openai import OpenAI


class RAGEngine:
    """Enhanced RAG Engine for PhishSim"""
    
    def __init__(self):
        self.chroma_path = os.getenv("CHROMADB_PATH", "./chroma_data")
        self.client = chromadb.PersistentClient(path=self.chroma_path)
        self.collection = None
        self.openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def initialize(self):
        """Load knowledge base into ChromaDB with improved chunking"""
        print("Initializing RAG Engine...")

        # Create or get collection
        self.collection = self.client.get_or_create_collection(
            name="phishing_training_kb",
            metadata={"description": "Phishing security awareness knowledge base"}
        )

        # Check if already populated
        existing_count = self.collection.count()
        if existing_count > 0:
            print(f"Knowledge base already loaded ({existing_count} chunks)")
            return
        
        # Load markdown files from knowledge base
        kb_path = "./backend/knowledge_base"
        if not os.path.exists(kb_path):
            kb_path = "./knowledge_base"  # Alternative path
        
        docs, metas, ids = [], [], []
        
        if os.path.exists(kb_path):
            for filename in os.listdir(kb_path):
                if filename.endswith('.md'):
                    filepath = os.path.join(kb_path, filename)
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                        # Improved chunking: 512 tokens (~2048 chars), 50 token overlap (~200 chars)
                        chunks = self._chunk_document(content, chunk_size=2048, overlap=200)
                        
                        for idx, chunk in enumerate(chunks):
                            if chunk.strip():  # Only add non-empty chunks
                                docs.append(chunk)
                                metas.append({
                                    "source": filename,
                                    "chunk_index": idx,
                                    "total_chunks": len(chunks)
                                })
                                ids.append(f"{filename}_{idx}")
        
        # Add documents to collection
        if docs:
            self.collection.add(
                documents=docs,
                metadatas=metas,
                ids=ids
            )
            print(f"Loaded {len(docs)} chunks from {len(set(m['source'] for m in metas))} files into ChromaDB")
        else:
            print("WARNING: No knowledge base files found")
    
    def _chunk_document(self, text: str, chunk_size: int = 2048, overlap: int = 200) -> List[str]:
        """
        Chunk document with overlap for better context preservation
        
        Args:
            text: Document text
            chunk_size: Size of each chunk in characters
            overlap: Overlap between chunks in characters
            
        Returns:
            List of text chunks
        """
        chunks = []
        start = 0
        text_length = len(text)
        
        while start < text_length:
            end = start + chunk_size
            
            # Try to break at paragraph or sentence boundary
            if end < text_length:
                # Look for paragraph break
                paragraph_break = text.rfind('\n\n', start, end)
                if paragraph_break != -1 and paragraph_break > start + chunk_size // 2:
                    end = paragraph_break
                else:
                    # Look for sentence break
                    sentence_break = text.rfind('. ', start, end)
                    if sentence_break != -1 and sentence_break > start + chunk_size // 2:
                        end = sentence_break + 1
            
            chunk = text[start:end].strip()
            if chunk:
                chunks.append(chunk)
            
            # Move start position with overlap
            start = end - overlap if end < text_length else text_length
        
        return chunks
    
    def retrieve_context(self, query: str, n_results: int = 4) -> Dict:
        """
        Retrieve relevant context from knowledge base
        
        Args:
            query: Search query
            n_results: Number of results to retrieve
            
        Returns:
            Dictionary with documents and sources
        """
        if not self.collection:
            return {"documents": "", "sources": []}
        
        try:
            # Retrieve more results than needed to ensure diversity
            results = self.collection.query(
                query_texts=[query],
                n_results=min(n_results * 3, 12)  # Get 3x requested, max 12
            )
            
            # Extract documents and sources
            documents = results['documents'][0] if results['documents'] else []
            metadatas = results['metadatas'][0] if results['metadatas'] else []
            
            # Filter for diversity: ensure we get chunks from different sources
            diverse_docs = []
            diverse_metas = []
            sources_used = set()
            
            # First pass: one chunk per unique source
            for doc, meta in zip(documents, metadatas):
                source = meta.get('source', 'unknown')
                if source not in sources_used:
                    diverse_docs.append(doc)
                    diverse_metas.append(meta)
                    sources_used.add(source)
                    if len(diverse_docs) >= n_results:
                        break
            
            # Second pass: fill remaining slots with best matches
            if len(diverse_docs) < n_results:
                for doc, meta in zip(documents, metadatas):
                    if len(diverse_docs) >= n_results:
                        break
                    # Add if not already included
                    if doc not in diverse_docs:
                        diverse_docs.append(doc)
                        diverse_metas.append(meta)
            
            # Combine documents into single context
            context = "\n\n".join(diverse_docs)
            
            # Extract unique sources
            sources = list(set(m['source'] for m in diverse_metas if 'source' in m))
            
            # Log retrieval for debugging
            print(f"RAG Retrieved {len(diverse_docs)} chunks from {len(sources)} sources: {sources}")

            return {
                "documents": context,
                "sources": sources,
                "chunk_count": len(diverse_docs)
            }
        except Exception as e:
            print(f"Error retrieving context: {e}")
            return {"documents": "", "sources": []}
    
    def generate_feedback(self, scenario: Dict, user_response: Dict, score: int) -> Dict:
        """
        Generate AI feedback using RAG (legacy method for compatibility)
        
        Args:
            scenario: Phishing scenario details
            user_response: User's response data
            score: Calculated score
            
        Returns:
            Feedback dictionary
        """
        # Build query for context retrieval
        query = f"{scenario.get('email_subject', '')} {scenario.get('email_body', '')[:200]}"
        context_data = self.retrieve_context(query, n_results=3)
        
        # Build prompt
        prompt = f"""You are a cybersecurity trainer. Analyze this phishing test:

SCENARIO:
Subject: {scenario.get('email_subject', 'N/A')}
Body: {scenario.get('email_body', 'N/A')[:300]}

USER RESPONSE:
- Identified as phishing: {user_response.get('is_phishing_identified', False)}
- Indicators found: {user_response.get('identified_indicators', [])}
- Score: {score}/100

SECURITY KNOWLEDGE:
{context_data['documents'][:1000]}

Provide feedback with:
1. What they did well
2. What they missed
3. How to improve

Be encouraging but educational. Keep under 200 words.
"""
        
        # Generate response
        try:
            response = self.openai_client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a cybersecurity trainer providing educational feedback."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=300
            )
            
            feedback_text = response.choices[0].message.content

            # Determine strengths and areas for improvement
            strengths = []
            areas_for_improvement = []

            if user_response.get('is_phishing_identified', False):
                strengths.append("Successfully identified the email as phishing")

            if len(user_response.get('identified_indicators', [])) > 2:
                strengths.append("Identified multiple phishing indicators")

            if score >= 80:
                strengths.append("Excellent phishing awareness demonstrated")

            # Areas for improvement based on what was missed
            actual_indicators = scenario.get('indicators', [])
            if isinstance(actual_indicators, str):
                import json
                try:
                    actual_indicators = json.loads(actual_indicators)
                except:
                    actual_indicators = []

            identified = user_response.get('identified_indicators', [])
            missed = [ind for ind in actual_indicators if ind not in str(identified)]

            if not user_response.get('is_phishing_identified', False):
                areas_for_improvement.append("Practice identifying suspicious emails - this was a phishing attempt")

            if missed:
                areas_for_improvement.append(f"Pay attention to: {missed[0]}")
                if len(missed) > 1:
                    areas_for_improvement.append(f"Also watch for: {missed[1]}")

            if score < 60:
                areas_for_improvement.append("Review common phishing tactics and red flags")

            return {
                "feedback_text": feedback_text,
                "score": score,
                "rag_sources": context_data['sources'],
                "strengths": strengths if strengths else ["Participated in the simulation"],
                "areas_for_improvement": areas_for_improvement if areas_for_improvement else ["Keep practicing to maintain awareness"],
                "additional_resources": []
            }
        except Exception as e:
            print(f"Error generating feedback: {e}")
            return {
                "feedback_text": "Thank you for completing the simulation. Review the phishing indicators to improve your awareness.",
                "score": score,
                "rag_sources": context_data['sources'],
                "strengths": [],
                "areas_for_improvement": [],
                "additional_resources": []
            }
    
    def check_status(self) -> str:
        """Check RAG engine status"""
        if not self.collection:
            return "not_initialized"
        
        try:
            count = self.collection.count()
            return f"healthy ({count} chunks loaded)"
        except:
            return "unhealthy"