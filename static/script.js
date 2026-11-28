
const input = document.getElementById("user-input");
const sendButton = document.getElementById("send-button");
const chatMessages = document.getElementById("chat-messages");
const loading = document.getElementById("loading");
const welcome = document.getElementById("welcome");

let conversationHistory = [];


function addMessage(message, sender) {
    const messageElement = document.createElement("div");

    messageElement.classList.add("message");

    if (sender === "user") {
        messageElement.classList.add("user-message");
    } else {
        messageElement.classList.add("bot-message");
    }

    messageElement.textContent = message;
    chatMessages.appendChild(messageElement);

    // Detect four multiple-choice options in an AI response
    if (sender === "bot") {
        const optionMatches = [
            ...message.matchAll(/^\s*([A-D])[\).]\s*(.+)$/gm)
        ];

        if (optionMatches.length === 4) {
            const optionsContainer = document.createElement("div");
            optionsContainer.classList.add("quiz-options");

            optionMatches.forEach(match => {
                const optionLetter = match[1];
                const optionText = match[2].trim();

                const optionButton = document.createElement("button");
                optionButton.classList.add("quiz-option");

                optionButton.textContent =
                    `${optionLetter}) ${optionText}`;

                optionButton.addEventListener("click", () => {
                    optionsContainer.querySelectorAll("button").forEach(button => {
                        button.disabled = true;
                    });

                    input.value = optionLetter;
                    sendMessage();
                });

                optionsContainer.appendChild(optionButton);
            });

            chatMessages.appendChild(optionsContainer);
        }
    }

    messageElement.scrollIntoView({
        behavior: "smooth",
        block: "end"
    });
}


async function sendMessage() {
    const message = input.value.trim();

    if (!message || sendButton.disabled) {
        return;
    }

    welcome.style.display = "none";

    addMessage(message, "user");

    input.value = "";
    sendButton.disabled = true;
    loading.classList.remove("hidden");

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                history: conversationHistory
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to get a response.");
        }

        addMessage(data.reply, "bot");

        conversationHistory.push(
            { role: "user", content: message },
            { role: "assistant", content: data.reply }
        );

    } catch (error) {
        addMessage(
            "Sorry, something went wrong. Please try again.",
            "bot"
        );

        console.error(error);

    } finally {
        loading.classList.add("hidden");
        sendButton.disabled = false;
        input.focus();
    }
}

function sendSuggestion(message) {
    input.value = message;
    sendMessage();
}

input.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});
