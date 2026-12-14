const chatForm = document.getElementById("chatForm");

const userInput = document.getElementById("userInput");

const chatArea = document.getElementById("chatArea");

const typingIndicator = document.getElementById("typingIndicator");

const sendButton = document.getElementById("sendButton");


function addMessage(message, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message", sender + "-message");

    const contentDiv = document.createElement("div");

    contentDiv.classList.add("message-content");

    const paragraph = document.createElement("p");

    paragraph.textContent = message;

    contentDiv.appendChild(paragraph);

    if (sender === "bot") {

        const avatar = document.createElement("div");

        avatar.classList.add("message-avatar");

        avatar.textContent = "AI";

        messageDiv.appendChild(avatar);
    }

    messageDiv.appendChild(contentDiv);

    chatArea.appendChild(messageDiv);

    chatArea.scrollTop = chatArea.scrollHeight;
}


chatForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const message = userInput.value.trim();

    if (!message) return;

    addMessage(message, "user");

    userInput.value = "";

    sendButton.disabled = true;

    typingIndicator.style.display = "block";

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.response || "Request failed.");
        }

        addMessage(data.response, "bot");

    }

    catch (error) {

        console.error(error);

        addMessage(
            "Sorry, something went wrong. Please try again.",
            "bot"
        );

    }

    finally {

        typingIndicator.style.display = "none";

        sendButton.disabled = false;

        userInput.focus();

    }

});