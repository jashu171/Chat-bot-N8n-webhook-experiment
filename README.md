# CHAT-Bot with N8n webhook - AI Chatbot with RAG Pipeline

A unified Flask application that combines a company website with an integrated AI chatbot powered by Google Gemini, ChromaDB vector store, and document processing capabilities. The system supports document uploads, semantic search, intelligent responses using Retrieval-Augmented Generation (RAG), and N8n webhook integration for external automation.

## Features

- **AI Chatbot Interface**: Interactive chat with Google Gemini LLM
- **Document Management**: Upload and process PDF, DOCX, PPTX, CSV, TXT, and MD files
- **Vector Store**: ChromaDB-based semantic search with sentence transformers
- **RAG Pipeline**: Retrieves relevant documents and generates context-aware responses
- **Company Website**: Multi-page website with About, Services, Pricing, and Contact sections
- **Webhook Integration**: N8N workflow integration for external automation
- **File Upload**: Secure file handling with size validation
- **Health Monitoring**: System status and health check endpoints

## Project Structure

```
.
├── app.py                          # Main Flask application
├── config.py                       # N8n webhook configuration
├── requirements.txt                # Python dependencies
├── .env                           # Environment variables (create from .env.example)
├── README.md                      # This file
│
├── chatbot_modules/               # Core chatbot functionality
│   ├── agents/                    # AI agents and coordinators
│   │   ├── mcp_coordinator.py     # MCP coordination logic
│   │   ├── mcp_ingestion_agent.py # Document ingestion
│   │   ├── mcp_llm_agent.py       # LLM agent
│   │   └── mcp_retrieval_agent.py # Retrieval logic
│   │
│   └── utils/                     # Utility modules
│       ├── document_parser.py     # Document parsing
│       ├── simple_vector_store.py # ChromaDB wrapper
│       ├── vector_store.py        # Vector store interface
│       ├── mcp_client.py          # MCP client
│       ├── mcp.py                 # MCP utilities
│       └── webhook_client.py      # N8n webhook integration
│
├── static/                        # Frontend assets
│   ├── css/                       # Stylesheets
│   ├── js/                        # JavaScript files
│   └── images/                    # Images and icons
│
├── templates/                     # HTML templates
│   ├── index.html                 # Home page
│   ├── company/                   # Company website pages
│   │   ├── index.html
│   │   ├── about.html
│   │   ├── services.html
│   │   ├── pricing.html
│   │   └── contact.html
│   └── chatbot/                   # Chatbot interface
│       └── index.html
│
├── uploads/                       # User uploaded documents
├── chroma_db/                     # ChromaDB vector store persistence
└── testing/                       # Test files
    ├── test_app.py
    ├── test_rag_pipeline.py
    ├── test_webhook_integration.py
    └── ...
```

## Prerequisites

- Python 3.8+
- pip (Python package manager)
- Google Gemini API key
- Optional: N8N instance for webhook integration

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/chat-bot-n8n-webhook.git
cd chat-bot-n8n-webhook
```

### 2. Create Virtual Environment

```bash
# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root (copy from `.env.example` if available):

```env
# Required
GEMINI_API_KEY=your_google_gemini_api_key_here

# Optional - Agent Configuration
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
DEFAULT_SEARCH_K=5
EMBEDDING_MODEL=all-MiniLM-L6-v2
LLM_MODEL=gemini-2.0-flash

# Optional - System Configuration
MAX_FILE_SIZE_MB=32
UPLOAD_FOLDER=uploads
LOG_LEVEL=INFO
API_HOST=0.0.0.0
API_PORT=4000
DEBUG=true
```

**Important**: Get your Google Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

## Running the Application

### Start the Server

```bash
# Activate virtual environment first
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate     # Windows

# Run the application
python app.py
```

The application will start on `http://localhost:4000`

### Access Points

- **Company Website**: http://localhost:4000/
- **AI Chatbot**: http://localhost:4000/chat
- **Health Check**: http://localhost:4000/health
- **About**: http://localhost:4000/about
- **Services**: http://localhost:4000/services
- **Pricing**: http://localhost:4000/pricing
- **Contact**: http://localhost:4000/contact

## API Endpoints

### Chat Endpoints

- **POST** `/query` - Send a query to the chatbot
  ```json
  {
    "query": "Your question here"
  }
  ```

- **POST** `/upload_files` - Upload documents
  - Accepts: PDF, DOCX, PPTX, CSV, TXT, MD files
  - Max size: 32MB (configurable)

- **GET** `/get_stats` - Get system statistics
  - Returns: Document count, vector store status, etc.

- **POST** `/clear_documents` - Clear all uploaded documents

## Webhook Endpoints

- **POST** `/call_webhook` - Trigger N8n webhook
  ```json
  {
    "data": "payload"
  }
  ```

### System Endpoints

- **GET** `/health` - Health check endpoint
- **GET** `/favicon.ico` - Favicon

## Configuration

### app.py Config Class

Key configuration options in `app.py`:

```python
config.upload_folder = "uploads"           # Upload directory
config.max_file_size_mb = 32               # Max file size
config.allowed_extensions = {...}          # Allowed file types
config.collection_name = "document_store"  # ChromaDB collection
config.persist_directory = "./chroma_db"   # Vector store location
config.embedding_model = "all-MiniLM-L6-v2" # Embedding model
config.model_name = "gemini-2.0-flash-exp" # LLM model
config.max_tokens = 2048                   # Max response tokens
config.temperature = 0.7                   # LLM temperature
config.chunk_size = 1000                   # Document chunk size
config.chunk_overlap = 200                 # Chunk overlap
```

### N8n Webhook Configuration

Edit `config.py` to configure N8n webhook:

```python
N8N_HOST = "localhost"  # or your N8N server IP
N8N_PORT = 5678
N8N_WEBHOOK_PATH = "webhook-test/chicago"
```

## Document Processing

### Supported File Types

- **PDF** (.pdf) - Via PyPDF2
- **Word** (.docx) - Via python-docx
- **PowerPoint** (.pptx) - Via python-pptx
- **CSV** (.csv) - Via pandas
- **Text** (.txt, .md) - Plain text

### Processing Pipeline

1. File upload validation (type, size)
2. Document parsing (extract text)
3. Text chunking (1000 chars with 200 char overlap)
4. Embedding generation (sentence-transformers)
5. Vector storage (ChromaDB)

## RAG Pipeline

The Retrieval-Augmented Generation pipeline:

1. **Query Embedding**: User query is converted to embeddings
2. **Semantic Search**: Find similar documents in vector store
3. **Context Retrieval**: Extract top-k relevant chunks
4. **Prompt Construction**: Build context-aware prompt
5. **LLM Generation**: Generate response with Google Gemini
6. **Response Return**: Send response to user

## Troubleshooting

### Issue: "GEMINI_API_KEY not found"

**Solution**: Ensure `.env` file exists with valid API key:
```bash
echo "GEMINI_API_KEY=your_key_here" > .env
```

### Issue: ChromaDB connection errors

**Solution**: Clear the vector store and restart:
```bash
rm -rf chroma_db/
python app.py
```

### Issue: Document upload fails

**Solution**: Check file size and type:
- Max size: 32MB (configurable in config)
- Allowed types: PDF, DOCX, PPTX, CSV, TXT, MD

### Issue: Port 4000 already in use

**Solution**: Change port in `.env`:
```env
API_PORT=5000
```

## Testing

Run tests from the `testing/` directory:

```bash
# Test RAG pipeline
python testing/test_rag_pipeline.py

# Test webhook integration
python testing/test_webhook_integration.py

# Test app endpoints
python testing/test_app.py
```

## Dependencies

### Core Framework
- **Flask** 3.0.0 - Web framework
- **Flask-CORS** 4.0.0 - CORS support
- **Werkzeug** 3.0.1 - WSGI utilities

### AI & ML
- **google-generativeai** 0.8.3 - Google Gemini API
- **sentence-transformers** 2.2.2 - Embeddings
- **chromadb** 0.4.22 - Vector database

### Document Processing
- **PyPDF2** 3.0.1 - PDF parsing
- **python-docx** 1.1.0 - DOCX parsing

### Utilities
- **python-dotenv** 1.0.0 - Environment variables
- **requests** 2.31.0 - HTTP client

See `requirements.txt` for complete list with versions.

## Performance Optimization

### For Production

1. **Disable Debug Mode**: Set `DEBUG=false` in `.env`
2. **Use Production Server**: Replace Flask dev server with Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:4000 app:app
   ```
3. **Optimize Chunk Size**: Adjust `CHUNK_SIZE` based on your documents
4. **Batch Processing**: Process multiple documents efficiently
5. **Vector Store Indexing**: Ensure ChromaDB is properly indexed

### Memory Management

- Clear old documents regularly: `POST /clear_documents`
- Monitor vector store size: `GET /get_stats`
- Implement document retention policies

## Security Considerations

1. **API Key Protection**: Never commit `.env` file to git
2. **File Upload Validation**: Only allowed file types accepted
3. **File Size Limits**: Enforced 32MB limit
4. **CORS Configuration**: Adjust as needed for your domain
5. **Input Sanitization**: Filenames are secured with `secure_filename()`

## Deployment

### Docker Deployment

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
ENV PYTHONUNBUFFERED=1

EXPOSE 4000

CMD ["python", "app.py"]
```

Build and run:

```bash
docker build -t embsys-intelligence .
docker run -p 4000:4000 --env-file .env embsys-intelligence
```

### Heroku Deployment

1. Create `Procfile`:
   ```
   web: gunicorn app:app
   ```

2. Deploy:
   ```bash
   heroku create your-app-name
   heroku config:set GEMINI_API_KEY=your_key
   git push heroku main
   ```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review test files for usage examples

## Roadmap

- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Custom LLM model support
- [ ] Real-time collaboration features
- [ ] Advanced document processing (OCR, tables)
- [ ] User authentication and roles
- [ ] API rate limiting
- [ ] Caching layer for frequent queries
- [ ] N8n workflow templates
- [ ] Advanced webhook retry logic

## Acknowledgments

- Google Gemini API for LLM capabilities
- ChromaDB for vector storage
- Sentence Transformers for embeddings
- Flask community for the excellent framework
- N8n for workflow automation

---

**Last Updated**: February 2026
**Version**: 1.0.0
**Project**: CHAT-Bot with N8n webhook
