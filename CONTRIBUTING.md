# Contributing to CHAT-Bot with N8n webhook

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the code, not the person
- Help others learn and grow

## Getting Started

### 1. Fork and Clone

```bash
# Fork the repository on GitHub
# Clone your fork
git clone https://github.com/yourusername/chat-bot-n8n-webhook.git
cd chat-bot-n8n-webhook
```

### 2. Set Up Development Environment

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env
# Edit .env with your configuration
```

### 3. Create a Feature Branch

```bash
git checkout -b feature/your-feature-name
# or for bug fixes
git checkout -b fix/bug-description
```

## Development Workflow

### Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and modular

### Example Function

```python
def process_document(file_path: str, chunk_size: int = 1000) -> List[str]:
    """
    Process a document and split into chunks.
    
    Args:
        file_path: Path to the document file
        chunk_size: Size of each chunk in characters
        
    Returns:
        List of text chunks
        
    Raises:
        FileNotFoundError: If file doesn't exist
        ValueError: If chunk_size is invalid
    """
    # Implementation here
    pass
```

### Commit Messages

Use clear, descriptive commit messages:

```bash
# Good
git commit -m "Add semantic search to RAG pipeline"
git commit -m "Fix ChromaDB connection timeout issue"
git commit -m "Update document parser for PPTX support"

# Avoid
git commit -m "fix stuff"
git commit -m "update"
```

### Testing

Before submitting a PR, test your changes:

```bash
# Run existing tests
python -m pytest testing/

# Test specific functionality
python testing/test_rag_pipeline.py

# Manual testing
python app.py
# Visit http://localhost:4000 in browser
```

## Submitting Changes

### 1. Push to Your Fork

```bash
git push origin feature/your-feature-name
```

### 2. Create a Pull Request

- Go to GitHub and create a PR from your fork
- Use a clear title: "Add feature X" or "Fix issue Y"
- Describe what changes you made and why
- Reference any related issues: "Fixes #123"

### 3. PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement

## Related Issues
Fixes #(issue number)

## Testing
Describe how you tested the changes

## Checklist
- [ ] Code follows style guidelines
- [ ] Comments added for complex logic
- [ ] Documentation updated
- [ ] Tests pass locally
- [ ] No new warnings generated
```

## Areas for Contribution

### High Priority

- [ ] Improve document parsing (OCR, table extraction)
- [ ] Add user authentication
- [ ] Implement caching layer
- [ ] Add API rate limiting
- [ ] Improve error handling

### Medium Priority

- [ ] Add more LLM model support
- [ ] Implement advanced analytics
- [ ] Add multi-language support
- [ ] Create admin dashboard
- [ ] Add webhook retry logic

### Low Priority

- [ ] UI/UX improvements
- [ ] Documentation enhancements
- [ ] Code refactoring
- [ ] Performance optimizations

## Bug Reports

Found a bug? Please report it:

1. Check if it's already reported in Issues
2. Create a new issue with:
   - Clear title
   - Detailed description
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment info (OS, Python version, etc.)

### Bug Report Template

```markdown
## Description
Brief description of the bug

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- OS: macOS/Linux/Windows
- Python: 3.x
- Browser: Chrome/Firefox/Safari

## Screenshots
If applicable, add screenshots
```

## Feature Requests

Have an idea? Share it:

1. Check if it's already requested
2. Create a new issue with:
   - Clear title
   - Detailed description
   - Use cases and benefits
   - Possible implementation approach

### Feature Request Template

```markdown
## Description
What feature would you like?

## Problem It Solves
Why is this needed?

## Proposed Solution
How should it work?

## Alternative Solutions
Other approaches considered

## Additional Context
Any other relevant information
```

## Documentation

Help improve documentation:

- Fix typos and unclear explanations
- Add examples and use cases
- Improve API documentation
- Create tutorials

### Documentation Guidelines

- Use clear, simple language
- Include code examples
- Add screenshots where helpful
- Keep it up-to-date

## Project Structure

```
chat-bot-n8n-webhook/
├── app.py                 # Main application
├── config.py              # N8n webhook configuration
├── requirements.txt       # Dependencies
├── README.md              # Project documentation
├── CONTRIBUTING.md        # This file
├── chatbot_modules/       # Core functionality
├── static/                # Frontend assets
├── templates/             # HTML templates
├── testing/               # Test files
└── uploads/               # User uploads
```

## Development Tips

### Debugging

```python
# Add logging
import logging
logger = logging.getLogger(__name__)
logger.debug("Debug message")
logger.info("Info message")
logger.error("Error message")

# Use print for quick debugging
print(f"Variable value: {variable}")
```

### Testing Locally

```bash
# Test file upload
curl -X POST -F "file=@test.pdf" http://localhost:4000/upload_files

# Test query
curl -X POST -H "Content-Type: application/json" \
  -d '{"query":"test question"}' \
  http://localhost:4000/query

# Test health
curl http://localhost:4000/health
```

### Common Issues

**Issue**: Import errors
```bash
# Solution: Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Issue**: Port already in use
```bash
# Solution: Change port in .env
API_PORT=5000
```

**Issue**: ChromaDB errors
```bash
# Solution: Clear and restart
rm -rf chroma_db/
python app.py
```

## Review Process

1. **Automated Checks**: Tests and linting run automatically
2. **Code Review**: Maintainers review your code
3. **Feedback**: Address any requested changes
4. **Approval**: Once approved, your PR will be merged

## Merging

Once approved:
- Maintainers will merge your PR
- Your contribution will be in the next release
- You'll be credited in the changelog

## Questions?

- Check existing issues and discussions
- Ask in PR comments
- Open a discussion thread
- Contact maintainers

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be recognized in:
- CONTRIBUTORS.md file
- Release notes
- GitHub contributors page

Thank you for contributing to CHAT-Bot with N8n webhook!
