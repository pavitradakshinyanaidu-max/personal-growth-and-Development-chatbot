"""
Demo script to show how the personal growth chatbot works
"""
import os
from langchain.text_splitter import CharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS

def demo_rag_pipeline():
    """Demonstrate the RAG pipeline without requiring API keys"""
    print("🌱 Personal Growth Chatbot - RAG Pipeline Demo")
    print("=" * 50)
    
    # Load knowledge base content
    with open("data/personal_growth_content.txt", "r", encoding="utf-8") as f:
        content = f.read()
    
    print(f"✓ Loaded knowledge base with {len(content)} characters")
    
    # Split the text into chunks
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=800,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_text(content)
    
    print(f"✓ Split content into {len(chunks)} chunks")
    
    # Create embeddings (this will download the model on first run)
    print("✓ Creating embeddings (this may take a moment)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # Create FAISS vector store
    print("✓ Creating vector store...")
    knowledge_base = FAISS.from_texts(chunks, embeddings)
    
    # Test similarity search
    test_question = "How can I develop better habits?"
    print(f"\n❓ Test question: {test_question}")
    
    # Search for similar documents
    docs = knowledge_base.similarity_search(test_question, k=2)
    
    print(f"✓ Found {len(docs)} relevant documents:")
    for i, doc in enumerate(docs, 1):
        # Show first 200 characters of each document
        preview = doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content
        print(f"  Document {i}: {preview}")
    
    print("\n✅ Demo completed successfully!")
    print("\nTo run the full chatbot with web interface:")
    print("  streamlit run chatbot.py")

if __name__ == "__main__":
    demo_rag_pipeline()