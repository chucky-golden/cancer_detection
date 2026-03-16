/* IMAGE PREVIEW BEFORE UPLOAD */

const fileInput = document.getElementById("fileInput")
const preview = document.getElementById("previewContainer")

fileInput.addEventListener("change", function () {

    const file = this.files[0]

    if (file) {

        const reader = new FileReader()

        reader.onload = function (e) {

            preview.innerHTML =
                "<h3>Preview</h3><img src='" + e.target.result + "' width='250'>"

        }

        reader.readAsDataURL(file)

    }

})

/* SHOW LOADING ANIMATION */

const form = document.getElementById("uploadForm")
const loading = document.getElementById("loading")

form.addEventListener("submit", function () {

    loading.style.display = "block"

})

/* ANIMATE CONFIDENCE BAR */

const bar = document.getElementById("confidenceBar")

if (bar) {

    let value = bar.getAttribute("data-value")

    setTimeout(() => {

        bar.style.width = value + "%"

    }, 500)
}


// Chatbot modal functionality
const chatbotBtn = document.getElementById("chatbotBtn");
const chatbotModal = document.getElementById("chatbotModal");
const closeChat = document.getElementById("closeChat");
const sendChat = document.getElementById("sendChat");
const chatInput = document.getElementById("chatInput");
const chatBody = document.getElementById("chatbotBody");

chatbotBtn.addEventListener("click", () => {
    chatbotModal.style.display = "flex";
});

closeChat.addEventListener("click", () => {
    chatbotModal.style.display = "none";
});

// Send message
sendChat.addEventListener("click", async () => {
    const userMessage = chatInput.value.trim();
    if (!userMessage) return;

    // Display user message
    const userDiv = document.createElement("div");
    userDiv.textContent = "You: " + userMessage;
    userDiv.style.fontWeight = "bold";
    chatBody.appendChild(userDiv);

    chatInput.value = "";
    chatBody.scrollTop = chatBody.scrollHeight;

    // Call Flask backend to get AI response
    const response = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: userMessage })
    });

    const data = await response.json();

    const aiDiv = document.createElement("div");
    aiDiv.textContent = "AI: " + data.reply;
    aiDiv.style.marginBottom = "10px";
    chatBody.appendChild(aiDiv);
    chatBody.scrollTop = chatBody.scrollHeight;
});

// Allow pressing Enter key
chatInput.addEventListener("keypress", function(e){
    if(e.key === "Enter") sendChat.click();
});