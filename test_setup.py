import sys
import subprocess

def test_imports():
    """Test that all required packages can be imported"""
    required_packages = [
        "langchain",
        "sentence_transformers",
        "faiss",
        "transformers",
        "torch",
        "streamlit"
    ]
    
    print("Testing package imports...")
    for package in required_packages:
        try:
            __import__(package)
            print(f"✓ {package} imported successfully")
        except ImportError as e:
            print(f"✗ Failed to import {package}: {e}")
            return False
    
    print("All packages imported successfully!")
    return True

def test_knowledge_base():
    """Test that the knowledge base can be loaded"""
    try:
        with open("data/personal_growth_content.txt", "r", encoding="utf-8") as f:
            content = f.read()
            print(f"✓ Knowledge base loaded successfully ({len(content)} characters)")
            return True
    except Exception as e:
        print(f"✗ Failed to load knowledge base: {e}")
        return False

if __name__ == "__main__":
    print("Testing Personal Growth Chatbot Setup...")
    print("=" * 50)
    
    imports_ok = test_imports()
    print()
    
    kb_ok = test_knowledge_base()
    print()
    
    if imports_ok and kb_ok:
        print("✓ All tests passed! You're ready to run the chatbot.")
        print("\nTo start the chatbot, run:")
        print("  streamlit run chatbot.py")
    else:
        print("✗ Some tests failed. Please check the errors above.")