"""
Simple demo script to show how the personal growth chatbot works
"""
import os

def show_knowledge_base():
    """Show the content of our knowledge base"""
    print("🌱 Personal Growth Chatbot - Knowledge Base Preview")
    print("=" * 50)
    
    # Load knowledge base content
    with open("data/personal_growth_content.txt", "r", encoding="utf-8") as f:
        content = f.read()
    
    print(f"✓ Loaded knowledge base with {len(content)} characters")
    
    # Show first few sections
    sections = content.split("##")
    print(f"✓ Found {len(sections)-1} topics in knowledge base:")
    
    for i, section in enumerate(sections[1:4], 1):  # Show first 3 topics
        lines = section.strip().split("\n")
        topic = lines[0].strip()
        print(f"  {i}. {topic}")
    
    print("\n✅ Knowledge base loaded successfully!")

def explain_rag_concept():
    """Explain how RAG works in our chatbot"""
    print("\n🤖 How the Chatbot Works (RAG Concept)")
    print("=" * 40)
    print("""
1. RETRIEVAL: When you ask a question, the chatbot searches 
   through the personal development knowledge base to find 
   the most relevant information.

2. AUGMENTED: The relevant information is combined with your
   question to provide context for the response.

3. GENERATION: A language model processes the context and 
   generates a helpful response based on the personal 
   development content.

This approach ensures accurate, contextually relevant 
responses without making up information.
    """)

def show_how_to_run():
    """Show how to run the full chatbot"""
    print("\n🚀 How to Run the Full Chatbot")
    print("=" * 30)
    print("""
To run the full interactive chatbot with web interface:

1. Open a terminal/command prompt in this folder
2. Run: streamlit run chatbot.py
3. Your browser will open automatically
4. Start chatting about personal development topics!

The chatbot covers:
• Goal setting and time management
• Habit formation and productivity
• Emotional intelligence and communication
• Learning strategies and skill development
• Resilience and mental strength
• Leadership and influence
• Mindfulness and self-awareness
• Work-life balance and financial literacy
• Health and wellness
• Networking and relationships
• Decision making
    """)

if __name__ == "__main__":
    show_knowledge_base()
    explain_rag_concept()
    show_how_to_run()