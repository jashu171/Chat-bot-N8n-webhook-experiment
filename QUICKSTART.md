# Quick Start Guide - CHAT-Bot with N8n webhook

Get up and running in 5 minutes!

## Prerequisites

- Python 3.8+
- Google Gemini API key (free from [makersuite.google.com](https://makersuite.google.com/app/apikey))

## 1. Clone & Setup (2 minutes)

```bash
# Clone the repository
git clone https://github.com/yourusername/embsys-intelligence.git
cd embsys-intelligence

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 2. Configure (1 minute)

```bash
# Copy environment template
cp .env.example .env

# Edit .env and add your API key
# Open .env and replace:
# GEMINI_API_KEY=your_google_gemini_api_key_here
```

Get your free API key: https://makersuite.google.com/app/apikey

## 3. Run (1 minute)

```bash
# Start the application
python app.py
```

You should see:
```
🚀 Working Embsys Intelligence Application
==================================================
✅ ChromaDB Vector Store
✅ Google Gemini LLM
✅ Document Parser

🌍 Company Website: http://localhost:4000
🤖 AI Chatbot: http://localhost:4000/chat
==================================================
```

## 4. Access (1 minute)

Open your browser:

- **Main Site**: http://localhost:4000
- **Chatbot**: http://localhost:4000/chat
- **About**: http://localhost:4000/about
- **Services**: http://localhost:4000/services
- **Pricing**: http://localhost:4000/pricing
- **Contact**: http://localhost:4000/contact

## Using the Chatbot

### 1. Upload Documents

1. Go to http://localhost:4000/chat
2. Click "Upload Files" button
3. Select PDF, DOCX, PPTX, CSV, TXT, or MD files
4. Wait for upload to complete

### 2. Ask Questions

1. Type your question in the chat box
2. Press Enter or click Send
3. The AI will search your documents and respond

### 3. Example Queries

- "What is the main topic of the documents?"
- "Summarize the key points"
- "What does the document say about [topic]?"
- "Find information about [specific term]"

## Common Issues

### Issue: "GEMINI_API_KEY not found"

**Solution**: 
```bash
# Make sure .env file exists and has your key
cat .env | grep GEMINI_API_KEY

# If empty, get a key from:
# https://makersuite.google.com/app/apikey
```

### Issue: Port 4000 already in use

**Solution**:
```bash
# Edit .env and change port
echo "API_PORT=5000" >> .env

# Then run
python app.py
```

### Issue: Module not found errors

**Solution**:
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## Next Steps

- Read [README.md](README.md) for full documentation
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for production setup
- See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute

## File Upload Limits

- **Max file size**: 32 MB
- **Supported formats**: PDF, DOCX, PPTX, CSV, TXT, MD
- **Max files per upload**: Unlimited (but recommended < 10)

## API Endpoints

### Chat

```bash
# Send a query
curl -X POST http://localhost:4000/query \
  -H "Content-Type: application/json" \
  -d '{"query":"Your question here"}'

# Upload files
curl -X POST -F "file=@document.pdf" \
  http://localhost:4000/upload_files

# Get statistics
curl http://localhost:4000/get_stats

# Clear documents
curl -X POST http://localhost:4000/clear_documents
```

## Keyboard Shortcuts

- **Enter**: Send message
- **Shift+Enter**: New line in message
- **Ctrl+L** (or **Cmd+L** on Mac): Clear chat

## Tips & Tricks

1. **Better Results**: Upload relevant documents first
2. **Specific Queries**: Ask specific questions for better answers
3. **Context**: The AI uses your documents for context
4. **Clear History**: Use "Clear Documents" to start fresh
5. **Multiple Files**: Upload multiple files for comprehensive knowledge base

## Performance Tips

- Upload documents in batches (5-10 at a time)
- Use specific file types (PDF works best)
- Keep documents under 10 MB each
- Clear old documents periodically

## Troubleshooting

### Slow responses?
- Check internet connection
- Reduce number of documents
- Clear browser cache

### Upload fails?
- Check file size (max 32 MB)
- Verify file format is supported
- Try uploading one file at a time

### Chat not working?
- Refresh the page
- Clear browser cache
- Check API key in .env

## Getting Help

1. Check [README.md](README.md) for detailed documentation
2. Review [DEPLOYMENT.md](DEPLOYMENT.md) for setup issues
3. Check existing GitHub issues
4. Create a new issue with details

## What's Next?

### For Development
- Explore the codebase in `chatbot_modules/`
- Check `testing/` for test examples
- Read [CONTRIBUTING.md](CONTRIBUTING.md)

### For Production
- Follow [DEPLOYMENT.md](DEPLOYMENT.md)
- Set `DEBUG=false` in `.env`
- Use Gunicorn or similar WSGI server
- Set up monitoring and logging

### For Customization
- Modify templates in `templates/`
- Update styles in `static/css/`
- Customize config in `app.py`

## System Requirements

| Component | Requirement |
|-----------|-------------|
| Python | 3.8+ |
| RAM | 2 GB minimum |
| Disk | 500 MB (+ space for documents) |
| Internet | Required for Gemini API |

## Supported Platforms

- macOS (Intel & Apple Silicon)
- Linux (Ubuntu, Debian, etc.)
- Windows (with WSL recommended)
- Docker (see DEPLOYMENT.md)

## License

MIT License - See [LICENSE](LICENSE) file

---

**Happy chatting!** 🚀

For more information, see [README.md](README.md)
