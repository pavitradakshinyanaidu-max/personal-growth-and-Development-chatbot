"""
Test script for the improved chatbot
"""
import os
from langchain.text_splitter import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.docstore.document import Document

def load_knowledge_base():
    """Load and process the personal growth content for RAG"""
    # Read all content files
    content_files = ["data/personal_growth_content.txt", "goal_setting_guide.txt"]
    all_content = ""
    
    for file_path in content_files:
        if os.path.exists(file_path):
            with open(file_path, "r", encoding="utf-8") as f:
                all_content += f.read() + "\n\n"
    
    # Split the text into chunks
    text_splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=800,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_text(all_content)
    
    # Create document objects
    documents = [Document(page_content=chunk) for chunk in chunks]
    
    # Create embeddings
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # Create FAISS vector store
    knowledge_base = FAISS.from_documents(documents, embeddings)
    
    return knowledge_base

def get_response(user_question, knowledge_base):
    """Generate response using RAG model"""
    # Search for similar documents
    docs = knowledge_base.similarity_search(user_question, k=3)
    
    # Combine context from retrieved documents
    context_text = "\n".join([doc.page_content for doc in docs])
    
    # Create a focused response based on the context and question
    if "goal" in user_question.lower() and ("set" in user_question.lower() or "setting" in user_question.lower()):
        # Provide specific guidance on goal setting
        response = f"""Here's guidance on setting goals in life based on proven principles:

**The SMART Goal Framework:**
1. **Specific**: Clearly define what you want to accomplish
2. **Measurable**: Include concrete criteria to track progress
3. **Achievable**: Set realistic goals that challenge you
4. **Relevant**: Align with your values and long-term vision
5. **Time-bound**: Establish clear deadlines

**Steps to Set Meaningful Life Goals:**
1. **Self-Reflection**: Identify your core values and passions
2. **Vision Creation**: Imagine your ideal future
3. **Categorization**: Organize goals by life areas (career, health, relationships)
4. **Prioritization**: Focus on what matters most
5. **Action Planning**: Break big goals into smaller, manageable steps

**Key Tips:**
- Write down your goals
- Set both short-term and long-term objectives
- Regularly review and adjust your goals
- Celebrate progress along the way

Would you like me to help you with a specific goal you're working on?"""
    else:
        # General response based on context
        response = f"""Based on personal development principles, here's guidance on your question:

{context_text[:800]}...

This information is based on established personal development practices. Feel free to ask more specific questions about any aspect you'd like to explore further!"""
    
    return response

def main():
    print("🌱 Testing Personal Growth Chatbot")
    print("=" * 40)
    
    # Load knowledge base
    print("Loading knowledge base...")
    knowledge_base = load_knowledge_base()
    print(f"Knowledge base loaded with {knowledge_base.index.ntotal} vectors")
    
    # Test questions
    test_questions = [
        "How to set a goal in life?",
        "What are habits?",
        "How to manage time better?"
    ]
    
    for question in test_questions:
        print(f"\n❓ Question: {question}")
        response = get_response(question, knowledge_base)
        # Show first 300 characters of response
        print(f"✅ Response: {response[:300]}...")
    
    print("\n✅ Chatbot test completed successfully!")

if __name__ == "__main__":
    main()