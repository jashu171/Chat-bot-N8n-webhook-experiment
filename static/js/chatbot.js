// Global variables
let isWelcomeVisible = true;
let chatHistory = [];

// Initialize the application
document.addEventListener('DOMContentLoaded', function () {
    initializeEventListeners();
    setupFileUpload();
    checkMemoryStatus();
    restoreWebhookHistory();
});

function checkMemoryStatus() {
    // Check if there are documents in memory by calling health endpoint
    fetch('/api/health')
        .then(response => response.json())
        .then(data => {
            // Check if system has documents (you might need to adjust this based on your health endpoint response)
            const hasDocuments = data.system_health &&
                data.system_health.coordinator &&
                data.system_health.coordinator.stats &&
                data.system_health.coordinator.stats.documents_processed > 0;
            updateMemoryStatus(hasDocuments);
        })
        .catch(error => {
            console.log('Could not check memory status:', error);
            // Default to empty state
            updateMemoryStatus(false);
        });
}

function initializeEventListeners() {
    // Welcome screen message input event listeners
    const messageInput = document.getElementById('messageInput');
    messageInput.addEventListener('keypress', function (e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });

    messageInput.addEventListener('input', function () {
        const sendBtn = document.getElementById('sendBtn');
        if (this.value.trim()) {
            sendBtn.style.color = '#6366f1';
        } else {
            sendBtn.style.color = '#d1d5db';
        }
    });

    // Chat message input event listeners
    const chatMessageInput = document.getElementById('chatMessageInput');
    chatMessageInput.addEventListener('keypress', function (e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendChatMessage();
        }
    });

    chatMessageInput.addEventListener('input', function () {
        const chatSendBtn = document.getElementById('chatSendBtn');
        if (this.value.trim()) {
            chatSendBtn.style.color = '#6366f1';
        } else {
            chatSendBtn.style.color = '#d1d5db';
        }
    });

    // Webhook method change listeners
    const webhookMethod = document.getElementById('webhookMethod');
    const chatWebhookMethod = document.getElementById('chatWebhookMethod');

    if (webhookMethod) {
        webhookMethod.addEventListener('change', function () {
            toggleWebhookDataField('webhookDataGroup', this.value);
        });
    }

    if (chatWebhookMethod) {
        chatWebhookMethod.addEventListener('change', function () {
            toggleWebhookDataField('chatWebhookDataGroup', this.value);
        });
    }

    // File input change listener
    document.getElementById('fileInput').addEventListener('change', handleFileUpload);
}

function setupFileUpload() {
    const fileInput = document.getElementById('fileInput');

    // Drag and drop functionality
    document.addEventListener('dragover', function (e) {
        e.preventDefault();
    });

    document.addEventListener('drop', function (e) {
        e.preventDefault();
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            fileInput.files = files;
            handleFileUpload();
        }
    });
}

function startNewChat() {
    // Clear chat messages
    const messagesContainer = document.getElementById('messages');
    messagesContainer.innerHTML = '';

    // Show welcome screen and hide chat input
    const welcomeScreen = document.getElementById('welcomeScreen');
    const chatInputContainer = document.getElementById('chatInputContainer');
    welcomeScreen.style.display = 'flex';
    chatInputContainer.style.display = 'none';
    isWelcomeVisible = true;

    // Clear inputs
    document.getElementById('messageInput').value = '';
    document.getElementById('chatMessageInput').value = '';

    // Reset chat history
    chatHistory = [];
}

function hideWelcomeScreen() {
    if (isWelcomeVisible) {
        const welcomeScreen = document.getElementById('welcomeScreen');
        const chatInputContainer = document.getElementById('chatInputContainer');
        welcomeScreen.style.display = 'none';
        chatInputContainer.style.display = 'block';
        isWelcomeVisible = false;
    }
}

function sendMessage() {
    const input = document.getElementById('messageInput');
    const message = input.value.trim();

    if (!message) return;

    hideWelcomeScreen();
    addMessage(message, 'user');
    input.value = '';

    // Show typing indicator
    showTypingIndicator();

    // Send request to backend
    sendQueryToBackend(message);
}

function sendChatMessage() {
    const input = document.getElementById('chatMessageInput');
    const message = input.value.trim();

    if (!message) return;

    addMessage(message, 'user');
    input.value = '';

    // Show typing indicator
    showTypingIndicator();

    // Send request to backend
    sendQueryToBackend(message);
}

function sendQueryToBackend(message) {
    fetch('/api/query', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: message })
    })
        .then(response => response.json())
        .then(data => {
            hideTypingIndicator();

            if (data.error) {
                addMessage('Sorry, I encountered an error processing your request. Please make sure you have uploaded some documents or try asking a general question.', 'assistant');
            } else {
                addMessage(data.answer, 'assistant');

                // Add source information if available
                if (data.context_chunks && data.context_chunks.length > 0) {
                    addSourceInfo(data.context_chunks[0]);
                }
            }

            // Update chat history
            chatHistory.push({
                user: message,
                assistant: data.answer || 'Error occurred',
                timestamp: new Date()
            });
        })
        .catch(error => {
            hideTypingIndicator();
            console.error('Error:', error);
            addMessage('Sorry, I encountered a network error. Please try again.', 'assistant');
        });
}

function sendSuggestion(suggestion) {
    const input = document.getElementById('messageInput');
    input.value = suggestion;
    sendMessage();
}

function addMessage(text, sender) {
    const messagesContainer = document.getElementById('messages');

    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;

    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar';
    avatarDiv.textContent = sender === 'user' ? 'U' : 'AI';

    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';

    const textDiv = document.createElement('div');
    textDiv.className = 'message-text';

    // Convert markdown to HTML for better display (simple conversion)
    if (sender === 'assistant') {
        textDiv.innerHTML = convertMarkdownToHTML(text);
    } else {
        textDiv.textContent = text;
    }

    contentDiv.appendChild(textDiv);
    messageDiv.appendChild(avatarDiv);
    messageDiv.appendChild(contentDiv);

    messagesContainer.appendChild(messageDiv);

    // Smooth scroll to bottom
    setTimeout(() => {
        messagesContainer.scrollTo({
            top: messagesContainer.scrollHeight,
            behavior: 'smooth'
        });
    }, 100);
}

function convertMarkdownToHTML(markdown) {
    let html = markdown;

    // Convert headers
    html = html.replace(/^## (.*$)/gm, '<h2>$1</h2>');
    html = html.replace(/^### (.*$)/gm, '<h3>$1</h3>');

    // Convert bold text
    html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');

    // Convert bullet points
    html = html.replace(/^• (.*$)/gm, '<li>$1</li>');

    // Wrap consecutive list items in ul tags
    html = html.replace(/(<li>.*<\/li>)/gs, function (match) {
        return '<ul>' + match + '</ul>';
    });

    // Convert tables (basic support)
    html = html.replace(/\|(.+)\|/g, function (match, content) {
        const cells = content.split('|').map(cell => cell.trim());
        const cellTags = cells.map(cell => `<td>${cell}</td>`).join('');
        return `<tr>${cellTags}</tr>`;
    });

    // Wrap table rows in table tags
    html = html.replace(/(<tr>.*<\/tr>)/gs, function (match) {
        return '<table class="response-table">' + match + '</table>';
    });

    // Convert line breaks
    html = html.replace(/\n/g, '<br>');

    // Clean up extra br tags around headers and lists
    html = html.replace(/<br><h([1-6])>/g, '<h$1>');
    html = html.replace(/<\/h([1-6])><br>/g, '</h$1>');
    html = html.replace(/<br><ul>/g, '<ul>');
    html = html.replace(/<\/ul><br>/g, '</ul>');
    html = html.replace(/<br><table/g, '<table');
    html = html.replace(/<\/table><br>/g, '</table>');

    return html;
}

function addSourceInfo(sourceText) {
    const messagesContainer = document.getElementById('messages');
    const lastMessage = messagesContainer.lastElementChild;

    if (lastMessage && lastMessage.classList.contains('assistant')) {
        const contentDiv = lastMessage.querySelector('.message-content');
        const sourceDiv = document.createElement('div');
        sourceDiv.className = 'message-source';
        sourceDiv.textContent = `Source: ${sourceText.substring(0, 150)}...`;
        contentDiv.appendChild(sourceDiv);
    }
}

function showTypingIndicator() {
    const messagesContainer = document.getElementById('messages');

    const typingDiv = document.createElement('div');
    typingDiv.className = 'message assistant typing-indicator';
    typingDiv.id = 'typingIndicator';

    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar';
    avatarDiv.textContent = 'AI';

    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';

    const textDiv = document.createElement('div');
    textDiv.className = 'message-text';
    textDiv.innerHTML = '<div class="typing-dots"><span></span><span></span><span></span></div>';

    contentDiv.appendChild(textDiv);
    typingDiv.appendChild(avatarDiv);
    typingDiv.appendChild(contentDiv);

    messagesContainer.appendChild(typingDiv);

    // Smooth scroll to bottom
    setTimeout(() => {
        messagesContainer.scrollTo({
            top: messagesContainer.scrollHeight,
            behavior: 'smooth'
        });
    }, 100);

    // Add typing animation CSS if not already added
    if (!document.getElementById('typingCSS')) {
        const style = document.createElement('style');
        style.id = 'typingCSS';
        style.textContent = `
            .typing-dots {
                display: flex;
                gap: 4px;
                align-items: center;
            }
            .typing-dots span {
                width: 6px;
                height: 6px;
                background-color: #b4b4b4;
                border-radius: 50%;
                animation: typing 1.4s infinite ease-in-out;
            }
            .typing-dots span:nth-child(1) { animation-delay: -0.32s; }
            .typing-dots span:nth-child(2) { animation-delay: -0.16s; }
            @keyframes typing {
                0%, 80%, 100% { transform: scale(0.8); opacity: 0.5; }
                40% { transform: scale(1); opacity: 1; }
            }
        `;
        document.head.appendChild(style);
    }
}

function hideTypingIndicator() {
    const typingIndicator = document.getElementById('typingIndicator');
    if (typingIndicator) {
        typingIndicator.remove();
    }
}

function handleFileUpload() {
    const files = document.getElementById('fileInput').files;
    if (files.length === 0) return;

    showUploadModal();

    const formData = new FormData();
    for (let i = 0; i < files.length; i++) {
        formData.append('files', files[i]);
    }

    fetch('/api/upload', {
        method: 'POST',
        body: formData
    })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                showUploadStatus(`<div class="error-message">Error: ${data.error}</div>`);
            } else {
                showUploadStatus(`
                <div class="success-message">
                    Successfully uploaded and processed ${data.uploaded_files.length} files:
                    <ul style="margin-top: 8px; padding-left: 20px;">
                        ${data.uploaded_files.map(file => `<li>${file}</li>`).join('')}
                    </ul>
                </div>
            `);

                // Update memory status to show documents are loaded
                updateMemoryStatus(true);
            }
        })
        .catch(error => {
            console.error('Upload error:', error);
            showUploadStatus('<div class="error-message">Network error occurred during upload</div>');
        });

    // Clear file input
    document.getElementById('fileInput').value = '';
}

function showUploadModal() {
    const modal = document.getElementById('uploadModal');
    const statusDiv = document.getElementById('uploadStatus');

    statusDiv.innerHTML = `
        <div class="loading">
            <div class="spinner"></div>
            <p>Processing documents...</p>
        </div>
    `;

    modal.style.display = 'block';
}

function showUploadStatus(html) {
    const statusDiv = document.getElementById('uploadStatus');
    statusDiv.innerHTML = html;
}

function closeModal() {
    const modal = document.getElementById('uploadModal');
    modal.style.display = 'none';
}

function toggleTools() {
    // Placeholder for tools functionality
    console.log('Tools functionality to be implemented');
}

function updateChatHistory() {
    const historyContainer = document.querySelector('.chat-history');

    // Only proceed if history container exists
    if (!historyContainer) return;

    // Clear existing history except the "New conversation" item
    const existingItems = historyContainer.querySelectorAll('.chat-history-item:not(.active)');
    existingItems.forEach(item => item.remove());

    // Add recent chats (last 10) including webhook interactions
    const recentChats = chatHistory.slice(-10).reverse();
    recentChats.forEach((chat, index) => {
        const historyItem = document.createElement('div');
        historyItem.className = 'chat-history-item';

        // Show different icons for webhook interactions
        const prefix = chat.type === 'webhook_interaction' ? '🔗 ' : '';
        historyItem.textContent = prefix + chat.user.substring(0, 30) + (chat.user.length > 30 ? '...' : '');
        historyItem.onclick = () => loadChatHistory(index);
        historyContainer.appendChild(historyItem);
    });
}

function loadChatHistory(index) {
    // Placeholder for loading specific chat history
    console.log('Loading chat history:', index);
}

// Close modal when clicking outside
window.onclick = function (event) {
    const modal = document.getElementById('uploadModal');
    if (event.target === modal) {
        closeModal();
    }
}

// Additional functions
function toggleConnectStore() {
    console.log('Connect store functionality to be implemented');
}

function exploreUsecases() {
    console.log('Explore usecases functionality to be implemented');
}

function clearMemory() {
    // Show confirmation dialog
    if (!confirm('Are you sure you want to clear all stored documents and memory? This action cannot be undone.')) {
        return;
    }

    // Show loading state
    const clearButtons = document.querySelectorAll('.clear-memory-btn, .header-clear-btn');
    clearButtons.forEach(btn => {
        btn.disabled = true;
        btn.style.opacity = '0.5';
        btn.innerHTML = `
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="2"/>
                <path d="M12 6v6l4 2" stroke="currentColor" stroke-width="2"/>
            </svg>
        `;
    });

    // Call the clear endpoint
    fetch('/api/clear', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert('Error clearing memory: ' + data.error);
            } else {
                // Show success message
                addMessage('✅ Memory cleared successfully! All stored documents have been removed from the database.', 'assistant');

                // Clear chat history
                chatHistory = [];

                // Clear webhook history
                clearWebhookHistory();

                // Update memory status indicator
                updateMemoryStatus(false);

                // Show success notification
                showClearSuccessNotification();
            }
        })
        .catch(error => {
            console.error('Error clearing memory:', error);
            alert('Network error occurred while clearing memory. Please try again.');
        })
        .finally(() => {
            // Reset button state
            clearButtons.forEach(btn => {
                btn.disabled = false;
                btn.style.opacity = '1';
                btn.innerHTML = `
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                    <path d="M3 6h18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    <path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    <path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    <line x1="10" y1="11" x2="10" y2="17" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                    <line x1="14" y1="11" x2="14" y2="17" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>
                </svg>
            `;
            });
        });
}

function clearWebhookHistory() {
    // Clear in-memory webhook history
    if (window.webhookHistory) {
        window.webhookHistory = [];
    }

    // Clear localStorage webhook history
    try {
        localStorage.removeItem('webhook_history');
    } catch (e) {
        console.warn('Could not clear webhook history from localStorage:', e);
    }
}

function restoreWebhookHistory() {
    try {
        const storedHistory = localStorage.getItem('webhook_history');
        if (storedHistory) {
            const webhookHistory = JSON.parse(storedHistory);
            window.webhookHistory = webhookHistory;

            // Optionally restore recent webhook responses to the chat interface
            // This could be implemented if needed for better UX
            console.log(`Restored ${webhookHistory.length} webhook responses from history`);
        }
    } catch (e) {
        console.warn('Could not restore webhook history from localStorage:', e);
        window.webhookHistory = [];
    }

    // Initialize webhook history if not exists
    if (!window.webhookHistory) {
        window.webhookHistory = [];
    }
}

function showClearSuccessNotification() {
    // Create and show a temporary success notification
    const notification = document.createElement('div');
    notification.className = 'clear-success-notification';
    notification.innerHTML = `
        <div class="notification-content">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M9 12l2 2 4-4" stroke="#10b981" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                <circle cx="12" cy="12" r="10" stroke="#10b981" stroke-width="2"/>
            </svg>
            <span>Memory cleared successfully!</span>
        </div>
    `;

    document.body.appendChild(notification);

    // Add CSS for notification if not already added
    if (!document.getElementById('clearNotificationCSS')) {
        const style = document.createElement('style');
        style.id = 'clearNotificationCSS';
        style.textContent = `
            .clear-success-notification {
                position: fixed;
                top: 20px;
                right: 20px;
                background: white;
                border: 1px solid #10b981;
                border-radius: 8px;
                padding: 12px 16px;
                box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
                z-index: 1000;
                animation: slideInRight 0.3s ease-out;
            }
            
            .notification-content {
                display: flex;
                align-items: center;
                gap: 8px;
                color: #10b981;
                font-weight: 500;
            }
            
            @keyframes slideInRight {
                from {
                    transform: translateX(100%);
                    opacity: 0;
                }
                to {
                    transform: translateX(0);
                    opacity: 1;
                }
            }
        `;
        document.head.appendChild(style);
    }

    // Remove notification after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideInRight 0.3s ease-out reverse';
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 300);
    }, 3000);
}

function updateMemoryStatus(hasDocuments) {
    const memoryStatus = document.getElementById('memoryStatus');
    if (!memoryStatus) return;

    if (hasDocuments) {
        memoryStatus.classList.remove('empty');
        memoryStatus.innerHTML = `
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M9 12l2 2 4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="2"/>
            </svg>
            <span>Memory Active</span>
        `;
        memoryStatus.title = "Documents are stored in memory";
    } else {
        memoryStatus.classList.add('empty');
        memoryStatus.innerHTML = `
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="2"/>
                <line x1="15" y1="9" x2="9" y2="15" stroke="currentColor" stroke-width="2"/>
                <line x1="9" y1="9" x2="15" y2="15" stroke="currentColor" stroke-width="2"/>
            </svg>
            <span>Memory Empty</span>
        `;
        memoryStatus.title = "No documents stored in memory";
    }
}

// Webh// Webhook functionality
function toggleWebhookPanel() {
    const welcomePanel = document.getElementById('webhookPanel');
    const chatPanel = document.getElementById('chatWebhookPanel');

    // Determine which panel to show based on current mode
    const panel = isWelcomeVisible ? welcomePanel : chatPanel;

    if (panel.style.display === 'none' || panel.style.display === '') {
        // Close any other open panels first
        if (welcomePanel) welcomePanel.style.display = 'none';
        if (chatPanel) chatPanel.style.display = 'none';

        // Show the appropriate panel
        panel.style.display = 'block';

        // Focus on the URL input
        const urlInput = isWelcomeVisible ?
            document.getElementById('webhookUrl') :
            document.getElementById('chatWebhookUrl');
        if (urlInput) {
            setTimeout(() => urlInput.focus(), 100);
        }
    } else {
        panel.style.display = 'none';
    }
}

function toggleWebhookDataField(groupId, method) {
    const dataGroup = document.getElementById(groupId);
    if (dataGroup) {
        dataGroup.style.display = method === 'POST' ? 'block' : 'none';
    }
}

function callWebhook() {
    // Determine which inputs to use based on current mode
    const isWelcome = isWelcomeVisible;
    const urlInput = isWelcome ?
        document.getElementById('webhookUrl') :
        document.getElementById('chatWebhookUrl');
    const methodSelect = isWelcome ?
        document.getElementById('webhookMethod') :
        document.getElementById('chatWebhookMethod');
    const dataTextarea = isWelcome ?
        document.getElementById('webhookData') :
        document.getElementById('chatWebhookData');

    const webhookUrl = urlInput.value.trim();
    const method = methodSelect.value;
    const dataText = dataTextarea.value.trim();

    // Validate webhook URL
    if (!webhookUrl) {
        alert('Please enter a webhook URL');
        urlInput.focus();
        return;
    }

    // Validate JSON data for POST requests
    let requestData = null;
    if (method === 'POST' && dataText) {
        try {
            requestData = JSON.parse(dataText);
        } catch (e) {
            alert('Invalid JSON data. Please check your JSON format.');
            dataTextarea.focus();
            return;
        }
    }

    // Show loading state
    showWebhookLoading(true);

    // Hide welcome screen if visible
    if (isWelcomeVisible) {
        hideWelcomeScreen();
    }

    // Add user message showing webhook call
    const webhookMessage = `🔗 Calling N8N webhook: ${method} ${webhookUrl}`;
    addMessage(webhookMessage, 'user');

    // Show typing indicator
    showTypingIndicator();

    // Prepare request payload
    const payload = {
        webhook_url: webhookUrl,
        method: method
    };

    if (requestData) {
        payload.data = requestData;
    }

    // Make the webhook call
    fetch('/api/webhook', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload)
    })
        .then(response => response.json())
        .then(data => {
            hideTypingIndicator();
            showWebhookLoading(false);

            if (data.status === 'success') {
                // Display successful webhook response
                displayWebhookResponse(data);

                // Close webhook panel
                toggleWebhookPanel();

                // Update chat history with webhook response
                chatHistory.push({
                    user: webhookMessage,
                    assistant: `Webhook response received successfully`,
                    webhook_data: data,
                    type: 'webhook_interaction',
                    timestamp: new Date()
                });
            } else {
                // Display error message
                const errorMessage = `❌ Webhook call failed: ${data.error || 'Unknown error'}`;
                addMessage(errorMessage, 'assistant');

                // Add error details if available
                if (data.error_code) {
                    addMessage(`Error Code: ${data.error_code}`, 'assistant');
                }
            }
        })
        .catch(error => {
            hideTypingIndicator();
            showWebhookLoading(false);
            console.error('Webhook call error:', error);

            const errorMessage = '❌ Network error occurred while calling webhook. Please check your connection and try again.';
            addMessage(errorMessage, 'assistant');
        });
}

function showWebhookLoading(show) {
    const buttons = document.querySelectorAll('.webhook-call-btn');
    buttons.forEach(button => {
        const textSpan = button.querySelector('.webhook-btn-text');
        const loadingDiv = button.querySelector('.webhook-loading');

        if (show) {
            button.disabled = true;
            textSpan.style.display = 'none';
            loadingDiv.style.display = 'flex';
        } else {
            button.disabled = false;
            textSpan.style.display = 'inline';
            loadingDiv.style.display = 'none';
        }
    });
}

function displayWebhookResponse(webhookData) {
    const messagesContainer = document.getElementById('messages');

    // Create webhook response message
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message assistant webhook-message';

    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar';
    avatarDiv.textContent = 'AI';

    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';

    // Create response container
    const responseDiv = document.createElement('div');
    responseDiv.className = 'webhook-response';

    // Create response header
    const headerDiv = document.createElement('div');
    headerDiv.className = 'webhook-response-header';
    headerDiv.innerHTML = `
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M9 12l2 2 4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="2"/>
        </svg>
        N8N Webhook Response
    `;

    // Create response content with enhanced formatting
    const responseContent = document.createElement('div');
    responseContent.className = 'webhook-response-content';

    // Format the response data with better structure
    const formattedData = formatWebhookResponseData(webhookData.data);
    responseContent.innerHTML = formattedData;

    // Create metadata section
    const metaDiv = document.createElement('div');
    metaDiv.className = 'webhook-response-meta';
    metaDiv.innerHTML = `
        <div class="meta-item">
            <strong>Status:</strong> ${webhookData.status_code}
        </div>
        <div class="meta-item">
            <strong>Time:</strong> ${webhookData.processing_time}s
        </div>
        <div class="meta-item">
            <strong>URL:</strong> ${webhookData.webhook_url}
        </div>
    `;

    // Assemble the response
    responseDiv.appendChild(headerDiv);
    responseDiv.appendChild(responseContent);
    responseDiv.appendChild(metaDiv);

    contentDiv.appendChild(responseDiv);
    messageDiv.appendChild(avatarDiv);
    messageDiv.appendChild(contentDiv);

    messagesContainer.appendChild(messageDiv);

    // Store webhook response in history
    storeWebhookResponse(webhookData);

    // Smooth scroll to bottom
    setTimeout(() => {
        messagesContainer.scrollTo({
            top: messagesContainer.scrollHeight,
            behavior: 'smooth'
        });
    }, 100);
}

function formatWebhookResponseData(data) {
    if (data === null || data === undefined) {
        return '<span class="webhook-null">null</span>';
    }

    if (typeof data === 'string') {
        // Try to parse as JSON first
        try {
            const parsed = JSON.parse(data);
            return formatJSON(parsed, 0);
        } catch (e) {
            // Return as plain text if not JSON
            return `<div class="webhook-text">${escapeHtml(data)}</div>`;
        }
    }

    if (typeof data === 'object') {
        return formatJSON(data, 0);
    }

    // For primitive types
    return `<span class="webhook-primitive">${escapeHtml(String(data))}</span>`;
}

function formatJSON(obj, indent = 0) {
    const indentStr = '  '.repeat(indent);
    const nextIndentStr = '  '.repeat(indent + 1);

    if (obj === null) {
        return '<span class="json-null">null</span>';
    }

    if (obj === undefined) {
        return '<span class="json-undefined">undefined</span>';
    }

    if (typeof obj === 'string') {
        return `<span class="json-string">"${escapeHtml(obj)}"</span>`;
    }

    if (typeof obj === 'number') {
        return `<span class="json-number">${obj}</span>`;
    }

    if (typeof obj === 'boolean') {
        return `<span class="json-boolean">${obj}</span>`;
    }

    if (Array.isArray(obj)) {
        if (obj.length === 0) {
            return '<span class="json-array">[]</span>';
        }

        let result = '<div class="json-array">[<div class="json-array-content">';
        obj.forEach((item, index) => {
            result += `<div class="json-array-item">${nextIndentStr}${formatJSON(item, indent + 1)}${index < obj.length - 1 ? ',' : ''}</div>`;
        });
        result += `</div>${indentStr}]</div>`;
        return result;
    }

    if (typeof obj === 'object') {
        const keys = Object.keys(obj);
        if (keys.length === 0) {
            return '<span class="json-object">{}</span>';
        }

        let result = '<div class="json-object">{<div class="json-object-content">';
        keys.forEach((key, index) => {
            result += `<div class="json-property">${nextIndentStr}<span class="json-key">"${escapeHtml(key)}"</span>: ${formatJSON(obj[key], indent + 1)}${index < keys.length - 1 ? ',' : ''}</div>`;
        });
        result += `</div>${indentStr}}</div>`;
        return result;
    }

    return `<span class="webhook-primitive">${escapeHtml(String(obj))}</span>`;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function storeWebhookResponse(webhookData) {
    // Initialize webhook history if not exists
    if (!window.webhookHistory) {
        window.webhookHistory = [];
    }

    // Add to in-memory history
    window.webhookHistory.unshift({
        timestamp: new Date().toISOString(),
        url: webhookData.webhook_url,
        status_code: webhookData.status_code,
        processing_time: webhookData.processing_time,
        data: webhookData.data
    });

    // Keep only last 50 responses
    if (window.webhookHistory.length > 50) {
        window.webhookHistory = window.webhookHistory.slice(0, 50);
    }

    // Store in localStorage for persistence
    try {
        localStorage.setItem('webhook_history', JSON.stringify(window.webhookHistory));
    } catch (e) {
        console.warn('Could not save webhook history to localStorage:', e);
    }
}



function toggleWebhookUrl(button) {
    const content = button.parentElement.querySelector('.webhook-url-content');
    const span = button.querySelector('span');
    const svg = button.querySelector('svg');

    if (content.style.display === 'none') {
        content.style.display = 'block';
        span.textContent = 'Hide URL';
        svg.style.transform = 'rotate(180deg)';
    } else {
        content.style.display = 'none';
        span.textContent = 'Show URL';
        svg.style.transform = 'rotate(0deg)';
    }
}

function storeWebhookResponseInHistory(webhookData) {
    // Create a webhook response entry for chat history
    const webhookEntry = {
        type: 'webhook_response',
        content: `N8N Webhook Response (${webhookData.status_code})`,
        raw_data: webhookData.data,
        webhook_url: webhookData.webhook_url,
        timestamp: webhookData.timestamp,
        processing_time: webhookData.processing_time,
        status_code: webhookData.status_code
    };

    // Add to chat history for memory integration
    if (!window.webhookHistory) {
        window.webhookHistory = [];
    }
    window.webhookHistory.push(webhookEntry);

    // Store in localStorage for persistence
    try {
        const existingHistory = JSON.parse(localStorage.getItem('webhook_history') || '[]');
        existingHistory.push(webhookEntry);
        // Keep only last 50 webhook responses
        if (existingHistory.length > 50) {
            existingHistory.splice(0, existingHistory.length - 50);
        }
        localStorage.setItem('webhook_history', JSON.stringify(existingHistory));
    } catch (e) {
        console.warn('Could not store webhook response in localStorage:', e);
    }
}

// Test webhook response persistence across browser sessions
function testWebhookPersistence() {
    const testData = {
        status: 'success',
        data: { test: 'persistence', timestamp: new Date().toISOString() },
        status_code: 200,
        processing_time: 0.1,
        webhook_url: 'http://test.example.com/webhook',
        timestamp: new Date().toISOString()
    };

    storeWebhookResponseInHistory(testData);
    console.log('Test webhook response stored. Refresh the page to test persistence.');
}

// Close webhook panel when clicking outside
document.addEventListener('click', function (event) {
    const webhookPanels = document.querySelectorAll('.webhook-panel');
    const webhookButtons = document.querySelectorAll('.webhook-btn');

    let clickedInsidePanel = false;
    let clickedWebhookButton = false;

    // Check if clicked inside any webhook panel
    webhookPanels.forEach(panel => {
        if (panel.contains(event.target)) {
            clickedInsidePanel = true;
        }
    });

    // Check if clicked on webhook button
    webhookButtons.forEach(button => {
        if (button.contains(event.target)) {
            clickedWebhookButton = true;
        }
    });

    // Close panels if clicked outside and not on webhook button
    if (!clickedInsidePanel && !clickedWebhookButton) {
        webhookPanels.forEach(panel => {
            panel.style.display = 'none';
        });
    }
});