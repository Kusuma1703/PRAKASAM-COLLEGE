# LLM-Based RAG System with Conversational Memory

## Overview

This project implements a Retrieval-Augmented Generation (RAG) system with conversational memory using a Large Language Model (LLM). The system searches the internet for content related to user queries, processes the retrieved content, and generates informative answers using OpenAI's API. The implementation includes a Flask backend for processing queries and storing conversation history, and a Streamlit frontend for user interaction.

## Key Features

- Web search and content retrieval using Serper API
- Web scraping with BeautifulSoup to extract relevant content
- Content processing and concatenation for context generation
- Response generation using OpenAI's GPT models
- Session-based conversational memory for follow-up questions
- Interactive Streamlit UI with chat history visualization
- Flask backend API with in-memory conversation storage

## Prerequisites

- Python 3.8 or above
- Serper API key (for web search)
- OpenAI API key (for LLM access)

## Setup Instructions

### Step 1: Open the folder in any IDE such as Visual Studio Code

```bash
cd llm-edge
```

### Step 2: Set Up a Virtual Environment

#### Using `venv`

```bash
python -m venv env
source env/bin/activate  # On Windows, use `env\Scripts\activate`
```

#### Using `conda`

```bash
conda create --name rag_env python=3.8
conda activate rag_env
```

### Step 3: Install Requirements

```bash
pip install -r requirements.txt
```

### Step 4: Set Up Environment Variables

1. Create a `.env` file in the root directory by copying the provided template:

```bash
cp .env.template .env
```

2. Edit the `.env` file and add your API keys:

```
SERPER_API_KEY=your_serper_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

You can optionally configure additional parameters:
```
MODEL_NAME=gpt-4-turbo  # Specify a different OpenAI model
MAX_RESULTS=5  # Change number of search results to fetch
```

### Step 5: Run the Flask Backend

Start the Flask server:

```bash
python flask_app/app.py
```

This will start the backend server on `localhost:5001`.

### Step 6: Run the Streamlit Frontend

In a new terminal, activate the virtual environment and run the Streamlit app:

```bash
source env/bin/activate  # On Windows, use `env\Scripts\activate`
streamlit run streamlit_app/app.py
```

### Step 7: Open the Application

Open your web browser and go to `http://localhost:8501`. You can now interact with the system by entering your query.

## Project Structure

- **utils.py**: Contains utility functions for searching articles, fetching content, concatenating it, and generating answers.
- **flask_app/app.py**: Flask backend that handles queries, maintains conversation history, and interacts with the utility functions.
- **streamlit_app/app.py**: Streamlit frontend for user interaction and chat visualization.
- **.env**: Stores API keys (not included in version control).
- **requirements.txt**: Lists the project dependencies.

## How It Works

1. The user enters a query in the Streamlit interface.
2. The query is sent to the Flask backend along with a session ID.
3. The backend uses Serper API to search for relevant articles.
4. The content of these articles is fetched and processed using BeautifulSoup.
5. The processed content, user query, and conversation history are used to generate a contextual answer using OpenAI's API.
6. The generated answer is sent back to the Streamlit interface and displayed to the user.
7. The conversation history is maintained for follow-up questions, allowing the system to understand context.

## How Conversational Memory Works

The system implements a simple but effective conversational memory mechanism:

1. **Session Management**: Each user session is assigned a unique identifier, allowing multiple users to interact with the system simultaneously without context overlap.

2. **In-Memory Storage**: The Flask backend maintains conversation histories in memory, keyed by session ID.

3. **Context Window**: When generating answers, the system includes recent conversation history (up to 5 previous exchanges) to provide the LLM with context for the current query.

4. **Limits**: To prevent memory issues, the conversation history is capped at 20 exchanges per session.

## Production Considerations

For a production environment, consider these enhancements:

1. **Database Storage**: Replace in-memory storage with a database (e.g., Redis, MongoDB) for persistence.
2. **Authentication**: Add user authentication to secure the API and data.
3. **Rate Limiting**: Implement rate limiting to prevent API abuse.
4. **Caching**: Add caching for search results to reduce API costs and improve response times.
5. **Error Handling**: Enhance error handling and logging for better troubleshooting.

## Extending the System

To further enhance the conversational capabilities, you could:

1. **Integrate Langchain**: Implement more sophisticated memory mechanisms using the Langchain framework.
2. **Add Vector Databases**: Store and retrieve document embeddings for faster and more relevant retrieval.
3. **Implement Retrieval Strategies**: Add different retrieval strategies based on query type.
4. **Fine-tune Models**: Fine-tune models for specific domains to improve answer quality.