document.addEventListener('DOMContentLoaded', () => {
    const chatBox = document.getElementById('chat-box');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const clearBtn = document.getElementById('clear-context');

    // Auto-focus input
    userInput.focus();

    // Event Listeners
    sendBtn.addEventListener('click', sendMessage);
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendMessage();
    });

    clearBtn.addEventListener('click', () => {
        location.reload(); // Simple session reset for demo
    });

    // Load History (optional for this MVP, but structure is there)
    // fetchHistory();

    function sendMessage() {
        const text = userInput.value.trim();
        if (!text) return;

        // 1. Render User Message
        appendMessage(text, 'user');
        userInput.value = '';

        // 2. Show loading state
        const loadingId = appendLoading();

        // 3. Send to API
        fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: text })
        })
        .then(response => response.json())
        .then(data => {
            // Remove loading indicator
            removeMessage(loadingId);
            
            // 4. Render Agent Response
            if (data.type === 'plan') {
                appendPlan(data.content, data.text);
            } else {
                appendMessage(data.text, 'agent');
            }
        })
        .catch(err => {
            removeMessage(loadingId);
            appendMessage("Sorry, something went wrong. Please try again.", 'agent');
            console.error(err);
        });
    }

    function appendMessage(text, sender) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message ${sender}-msg`;
        
        const avatar = document.createElement('div');
        avatar.className = 'avatar';
        avatar.textContent = sender === 'agent' ? 'AI' : 'You';
        
        const content = document.createElement('div');
        content.className = 'content';
        content.textContent = text;
        
        msgDiv.appendChild(avatar);
        msgDiv.appendChild(content);
        
        chatBox.appendChild(msgDiv);
        scrollToBottom();
        return msgDiv.id = 'msg-' + Date.now();
    }

    function appendPlan(plan, text) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `message agent-msg`;
        
        const avatar = document.createElement('div');
        avatar.className = 'avatar';
        avatar.textContent = 'AI';
        
        const content = document.createElement('div');
        content.className = 'content';
        
        // Text intro
        const p = document.createElement('p');
        p.textContent = text;
        content.appendChild(p);

        // Plan Widget
        const widget = document.createElement('div');
        widget.className = 'plan-widget';
        
        const header = document.createElement('div');
        header.className = 'plan-header';
        header.innerHTML = `<span>${plan.title}</span><span>${plan.start_date.split(' ')[0]}</span>`;
        widget.appendChild(header);

        const body = document.createElement('div');
        body.className = 'plan-body';
        
        plan.modules.forEach(mod => {
            const weekDiv = document.createElement('div');
            weekDiv.className = 'week-module';
            weekDiv.innerHTML = `
                <div class="week-title">Week ${mod.week}</div>
                <div class="module-topic">${mod.topic}</div>
            `;
            body.appendChild(weekDiv);
        });
        
        widget.appendChild(body);
        content.appendChild(widget);
        
        msgDiv.appendChild(avatar);
        msgDiv.appendChild(content);
        
        chatBox.appendChild(msgDiv);
        scrollToBottom();
    }

    function appendLoading() {
        const id = 'loading-' + Date.now();
        const msgDiv = document.createElement('div');
        msgDiv.className = 'message agent-msg';
        msgDiv.id = id;
        msgDiv.innerHTML = `
            <div class="avatar">AI</div>
            <div class="content">Thinking...</div>
        `;
        chatBox.appendChild(msgDiv);
        scrollToBottom();
        return id;
    }

    function removeMessage(id) {
        const el = document.getElementById(id);
        if (el) el.remove();
    }

    function scrollToBottom() {
        chatBox.scrollTop = chatBox.scrollHeight;
    }
});
