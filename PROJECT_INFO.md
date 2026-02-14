# Project Information - CHAT-Bot with N8n webhook

## Project Overview

**Name**: CHAT-Bot with N8n webhook  
**Version**: 1.0.0  
**Last Updated**: February 2026  
**License**: MIT

## What is CHAT-Bot with N8n webhook?

A unified Flask application that combines a company website with an integrated AI chatbot powered by Google Gemini, ChromaDB vector store, and document processing capabilities. The system supports document uploads, semantic search, intelligent responses using Retrieval-Augmented Generation (RAG), and N8n webhook integration for external automation.

## Key Features

✅ **AI Chatbot Interface** - Interactive chat with Google Gemini LLM  
✅ **Document Management** - Upload and process multiple file types  
✅ **Vector Store** - ChromaDB-based semantic search  
✅ **RAG Pipeline** - Retrieves relevant documents and generates context-aware responses  
✅ **Company Website** - Multi-page website with About, Services, Pricing, Contact  
✅ **N8n Webhook Integration** - External automation and workflow integration  
✅ **File Upload** - Secure file handling with validation  
✅ **Health Monitoring** - System status and health check endpoints  

## Technology Stack

### Backend
- **Framework**: Flask 3.0.0
- **LLM**: Google Gemini API
- **Vector Database**: ChromaDB 0.4.22
- **Embeddings**: Sentence Transformers 2.2.2
- **Document Processing**: PyPDF2, python-docx

### Frontend
- **HTML/CSS/JavaScript**: Custom responsive design
- **Styling**: Modern CSS with responsive layout
- **Interactivity**: Vanilla JavaScript

### Infrastructure
- **Python**: 3.8+
- **Package Manager**: pip
- **Virtual Environment**: venv
- **Deployment**: Docker, Heroku, AWS, DigitalOcean

## Project Structure

```
chat-bot-n8n-webhook/
├── app.py                          # Main Flask application
├── config.py                       # N8n webhook configuration
├── requirements.txt                # Python dependencies
├── .env.example                    # Environment template
├── README.md                       # Full documentation
├── QUICKSTART.md                   # Quick start guide
├── DEPLOYMENT.md                   # Deployment instructions
├── CONTRIBUTING.md                 # Contribution guidelines
├── LICENSE                         # MIT License
│
├── chatbot_modules/                # Core chatbot functionality
│   ├── agents/                     # AI agents
│   │   ├── mcp_coordinator.py
│   │   ├── mcp_ingestion_agent.py
│   │   ├── mcp_llm_agent.py
│   │   └── mcp_retrieval_agent.py
│   └── utils/                      # Utilities
│       ├── document_parser.py
│       ├── simple_vector_store.py
│       ├── vector_store.py
│       ├── mcp_client.py
│       ├── mcp.py
│       └── webhook_client.py
│
├── static/                         # Frontend assets
│   ├── css/                        # Stylesheets
│   ├── js/                         # JavaScript
│   └── images/                     # Images
│
├── templates/                      # HTML templates
│   ├── index.html
│   ├── company/
│   │   ├── index.html
│   │   ├── about.html
│   │   ├── services.html
│   │   ├── pricing.html
│   │   └── contact.html
│   └── chatbot/
│       └── index.html
│
├── uploads/                        # User uploaded documents
├── chroma_db/                      # Vector store persistence
└── testing/                        # Test files
```

## Getting Started

### Quick Start (5 minutes)

```bash
# 1. Clone repository
git clone https://github.com/yourusername/chat-bot-n8n-webhook.git
cd chat-bot-n8n-webhook

# 2. Setup environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure
cp .env.example .env
# Edit .env with your GEMINI_API_KEY

# 5. Run
python app.py
```

Visit: http://localhost:4000

See [QUICKSTART.md](QUICKSTART.md) for detailed instructions.

## Documentation

- **[README.md](README.md)** - Complete project documentation
- **[QUICKSTART.md](QUICKSTART.md)** - Get started in 5 minutes
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Deploy to production
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contribution guidelines
- **[LICENSE](LICENSE)** - MIT License

## API Endpoints

### Chat
- `POST /query` - Send a query to the chatbot
- `POST /upload_files` - Upload documents
- `GET /get_stats` - Get system statistics
- `POST /clear_documents` - Clear all documents

### Webhook
- `POST /call_webhook` - Trigger N8n webhook

### System
- `GET /health` - Health check
- `GET /favicon.ico` - Favicon

## Environment Variables

### Required
- `GEMINI_API_KEY` - Google Gemini API key

### Optional
- `API_PORT` - Server port (default: 4000)
- `API_HOST` - Server host (default: 0.0.0.0)
- `DEBUG` - Debug mode (default: true)
- `CHUNK_SIZE` - Document chunk size (default: 1000)
- `CHUNK_OVERLAP` - Chunk overlap (default: 200)
- `MAX_FILE_SIZE_MB` - Max upload size (default: 32)

See [.env.example](.env.example) for all options.

## Supported File Types

- PDF (.pdf)
- Word (.docx)
- PowerPoint (.pptx)
- CSV (.csv)
- Text (.txt)
- Markdown (.md)

## System Requirements

| Component | Requirement |
|-----------|-------------|
| Python | 3.8+ |
| RAM | 2 GB minimum |
| Disk | 500 MB + document storage |
| Internet | Required for Gemini API |

## Deployment Options

- **Local Development** - Flask dev server
- **Docker** - Containerized deployment
- **Heroku** - Cloud platform
- **AWS** - Elastic Beanstalk or EC2
- **DigitalOcean** - Droplet or App Platform

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.

## Performance

### Optimization Tips
- Upload documents in batches (5-10 at a time)
- Use specific file types (PDF works best)
- Keep documents under 10 MB each
- Clear old documents periodically

### Production Recommendations
- Use Gunicorn or similar WSGI server
- Set `DEBUG=false`
- Enable HTTPS/SSL
- Set up monitoring and logging
- Use load balancer for scaling

## Security

- API keys stored in `.env` (never commit to git)
- File upload validation (type and size)
- Filename sanitization
- CORS configuration
- Input validation

## Troubleshooting

### Common Issues

**Port already in use**
```bash
# Change port in .env
API_PORT=5000
```

**API key not found**
```bash
# Ensure .env has your key
echo "GEMINI_API_KEY=your_key" > .env
```

**ChromaDB errors**
```bash
# Clear and restart
rm -rf chroma_db/
python app.py
```

See [README.md](README.md) for more troubleshooting.

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Areas for Contribution
- Bug fixes and improvements
- Documentation enhancements
- Feature implementations
- Performance optimizations
- UI/UX improvements

## Roadmap

- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Custom LLM model support
- [ ] Real-time collaboration
- [ ] Advanced document processing (OCR)
- [ ] User authentication
- [ ] API rate limiting
- [ ] Caching layer
- [ ] N8n workflow templates
- [ ] Advanced webhook retry logic

## Support

- 📖 Check [README.md](README.md) for documentation
- 🚀 See [QUICKSTART.md](QUICKSTART.md) for quick start
- 🐛 Report issues on GitHub
- 💬 Open discussions for questions

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Acknowledgments

- Google Gemini API for LLM capabilities
- ChromaDB for vector storage
- Sentence Transformers for embeddings
- Flask community for the framework
- N8n for workflow automation

## Contact & Social

- GitHub: [your-github-url]
- Email: [your-email]
- Website: [your-website]

---

**Version**: 1.0.0  
**Last Updated**: February 2026  
**Status**: Active Development  
**License**: MIT
