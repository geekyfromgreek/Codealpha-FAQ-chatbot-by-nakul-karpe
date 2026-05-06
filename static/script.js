// Grabbing elements from the page
const display = document.getElementById('chat-display');
const input = document.getElementById('user-input-field');
const btn = document.getElementById('send-button');

// Function to add a message bubble to the screen
function createMessage(text, type) {
    const bubble = document.createElement('div');
    bubble.className = `message ${type}-message`;
    bubble.innerText = text;
    display.appendChild(bubble);

    // Smooth scroll to the newest message
    display.scrollTop = display.scrollHeight;
}

// Show those bouncing dots while the bot is "thinking"
function showTyping() {
    const dots = document.createElement('div');
    dots.className = 'typing-dots';
    dots.id = 'typing-indicator';
    dots.innerHTML = '<span></span><span></span><span></span>';
    display.appendChild(dots);
    display.scrollTop = display.scrollHeight;
}

// Remove the typing dots after bot responds
function removeTyping() {
    const dots = document.getElementById('typing-indicator');
    if (dots) dots.remove();
}

// Main function - handles sending message to Flask backend
async function handleChat() {
    const userText = input.value.trim();

    // Don't send empty messages
    if (userText === "") return;

    // 1. Show the user's message on screen
    createMessage(userText, 'user');
    input.value = "";

    // 2. Show typing animation
    showTyping();

    // 3. Send the message to our Flask server
    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: userText })
        });

        const data = await response.json();

        // 4. Remove typing dots and show bot's reply
        removeTyping();
        createMessage(data.response, 'bot');

    } catch (err) {
        removeTyping();
        createMessage("Sorry, I'm having trouble connecting to the server.", 'bot');
        console.error("Fetch Error:", err);
    }
}

// Send on button click
btn.addEventListener('click', handleChat);

// Send on Enter key
input.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') handleChat();
});
