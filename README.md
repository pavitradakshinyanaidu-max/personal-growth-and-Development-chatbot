# Personal Growth & Development Chatbot

This is a RAG (Retrieval-Augmented Generation) based chatbot focused on personal growth and development topics. It uses free open-source models instead of paid APIs like OpenAI.

## Features

- Free to use (no API key required)
- Knowledge base on personal development topics
- RAG implementation for accurate responses
- Streamlit web interface

## Technologies Used

- **Langchain**: Framework for developing applications with LLMs
- **Hugging Face Transformers**: Free open-source models
- **FAISS**: Vector database for similarity search
- **Streamlit**: Web interface
- **Sentence Transformers**: Embedding models

## Setup Instructions

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up Hugging Face token** (optional but recommended for better performance):
   - Create a free account at [Hugging Face](https://huggingface.co/)
   - Generate an access token from your account settings
   - Set the token as an environment variable:
     ```bash
     export HUGGINGFACEHUB_API_TOKEN=your_token_here
     ```
   - On Windows:
     ```cmd
     set HUGGINGFACEHUB_API_TOKEN=your_token_here
     ```

3. **Run the application**:
   ```bash
   streamlit run chatbot.py
   ```

## How It Works

1. The chatbot loads a knowledge base of personal development content
2. When you ask a question, it:
   - Searches for relevant information in the knowledge base
   - Uses a language model to generate a response based on the retrieved information
   - Provides an answer focused on personal growth and development

## Customization

You can expand the knowledge base by adding more content to `data/personal_growth_content.txt`.

## Models Used

- **Embedding Model**: `all-MiniLM-L6-v2` (for creating vector representations)
- **Language Model**: `google/flan-t5-base` (for generating responses)

## Limitations

- Responses may be slower than commercial APIs
- The free models may have limitations compared to paid alternatives
- Requires internet connection for the first run to download models