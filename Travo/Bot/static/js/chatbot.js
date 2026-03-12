/**
 * Travo AI Chatbot Logic
 * Handles user input, UI state management, and Django API communication.
 */

// --- DOM Elements ---
const chatWindow = document.getElementById('chat-window');
const chatInput = document.getElementById('chat-input');
const sendBtn = document.getElementById('send-btn');

// --- Configuration ---
const THINKING_BUBBLE_ID = 'travo-thinking-state';

/**
 * 1. CSRF Token Helper
 * Extracts the CSRF token from cookies to secure POST requests for Django.
 */
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

/**
 * 2. Thinking State Handler
 * Manages the UI lifecycle during asynchronous API calls.
 * @param {boolean} isThinking - The loading state of the AI.
 */
function setThinking(isThinking) {
    if (isThinking) {
        // Disable input elements to prevent multiple submissions
        sendBtn.disabled = true;
        chatInput.disabled = true;

        // Inject the loading bubble into the chat window
        const thinkingHtml = `
            <div id="${THINKING_BUBBLE_ID}" class="flex gap-4 max-w-3xl animate-pulse">
                <div class="w-10 h-10 travel-gradient rounded-xl flex items-center justify-center text-white shadow-md">
                    <i class="fas fa-robot text-sm"></i>
                </div>
                <div class="bg-white border border-slate-200 text-slate-500 p-4 rounded-2xl rounded-tl-none shadow-sm flex items-center gap-3">
                    <i class="fas fa-circle-notch animate-spin text-sky-500"></i>
                    <span class="text-xs italic">Travo is exploring routes...</span>
                </div>
            </div>`;
        chatWindow.insertAdjacentHTML('beforeend', thinkingHtml);
    } else {
        // Re-enable inputs once the response is received
        sendBtn.disabled = false;
        chatInput.disabled = false;
        
        // Remove the thinking bubble from the DOM
        const bubble = document.getElementById(THINKING_BUBBLE_ID);
        if (bubble) bubble.remove();
        
        chatInput.focus();
    }
    scrollToBottom();
}

/**
 * 3. UI Rendering Helper
 * Injects user or AI messages into the chat container.
 * @param {string} role - 'user' or 'ai'
 * @param {string} text - The raw message content
 */
function appendMessage(role, text) {
    const isAi = role === 'ai';
    
    // Convert Markdown to HTML for AI responses using marked.js
    const content = isAi ? marked.parse(text) : text;

    const msgHtml = `
        <div class="flex gap-4 ${isAi ? '' : 'flex-row-reverse ml-auto'} max-w-4xl animate-slideUp mb-4">
            <div class="w-10 h-10 ${isAi ? 'travel-gradient' : 'bg-slate-800'} rounded-xl flex-shrink-0 flex items-center justify-center text-white shadow-lg">
                <i class="fas fa-${isAi ? 'robot' : 'user'} text-sm"></i>
            </div>
            <div class="${isAi ? 'bg-white border border-slate-200 text-slate-700' : 'travel-gradient text-white'} p-5 rounded-2xl ${isAi ? 'rounded-tl-none' : 'rounded-tr-none'} shadow-sm leading-relaxed">
                ${content}
            </div>
        </div>`;
    chatWindow.insertAdjacentHTML('beforeend', msgHtml);
    scrollToBottom();
}

/**
 * Smoothly scrolls the chat window to the latest message.
 */
function scrollToBottom() {
    chatWindow.scrollTo({ top: chatWindow.scrollHeight, behavior: 'smooth' });
}

/**
 * 4. Main Controller
 * Orchestrates the flow between the UI and the Backend API.
 */
async function handleChat() {
    const text = chatInput.value.trim();
    if (!text) return;

    // Display User input in the UI
    appendMessage('user', text);
    chatInput.value = '';

    // START: Thinking State
    setThinking(true);

    try {
       const response = await fetch('/chat-api/', { // Make sure the slash is there!
    method: 'POST',     headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({ message: text })
        });

        if (!response.ok) throw new Error('API request failed');

        const data = await response.json();

        // END: Thinking State
        setThinking(false);

        if (data.reply) {
            appendMessage('ai', data.reply);
        }
    } catch (error) {
        // Ensure UI is unlocked even if an error occurs
        setThinking(false);
        appendMessage('ai', "❌ Sorry, I'm having trouble reaching the travel database. Please try again.");
        console.error("Chat Execution Error:", error);
    }
}

// --- Event Listeners ---
sendBtn.addEventListener('click', handleChat);
chatInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') handleChat();
});