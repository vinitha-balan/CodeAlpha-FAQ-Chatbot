
const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const messages = document.getElementById("messages");
const sendBtn = document.getElementById("send-btn");

function addMessage(text, who) {
  const row = document.createElement("div");
  row.className = `message-row ${who}-row`;
  const avatar = document.createElement("div");
  avatar.className = "mini-avatar";
  avatar.textContent = who === "user" ? "Y" : "H";
  const wrap = document.createElement("div");
  wrap.className = "bubble-wrap";
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  const time = document.createElement("span");
  time.className = "time";
  time.textContent = new Date().toLocaleTimeString([], {hour:"2-digit", minute:"2-digit"});
  wrap.append(bubble, time);
  row.append(avatar, wrap);
  messages.appendChild(row);
  messages.scrollTop = messages.scrollHeight;
}

async function sendMessage(message) {
  const clean = message.trim();
  if (!clean) return;
  addMessage(clean, "user");
  input.value = "";
  sendBtn.disabled = true;
  sendBtn.querySelector("span").textContent = "Thinking";
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({message: clean})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.answer || "Unable to process your question.");
    addMessage(data.answer, "bot");
  } catch (error) {
    addMessage("Sorry, I couldn't connect to the chatbot. Please check that the app is running and try again.", "bot");
  } finally {
    sendBtn.disabled = false;
    sendBtn.querySelector("span").textContent = "Send";
    input.focus();
  }
}

form.addEventListener("submit", event => {
  event.preventDefault();
  sendMessage(input.value);
});
document.querySelectorAll(".suggestions button").forEach(button => {
  button.addEventListener("click", () => sendMessage(button.textContent));
});
document.getElementById("clear-chat").addEventListener("click", () => {
  messages.innerHTML = '<div class="message-row bot-row"><div class="mini-avatar">H</div><div class="bubble-wrap"><div class="bubble">New conversation started. What can I help you with?</div><span class="time">Just now</span></div></div>';
  input.focus();
});
