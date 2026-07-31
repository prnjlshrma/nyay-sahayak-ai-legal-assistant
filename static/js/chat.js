(function () {
  "use strict";

  const chatLog = document.getElementById("chat-log");
  const chatForm = document.getElementById("chat-form");
  const chatInput = document.getElementById("chat-input");
  const sendBtn = document.getElementById("send-btn");
  const sampleList = document.getElementById("sample-list");

  let entryCount = 1; // entry 01 is the assistant's opening message
  let history = []; // {role, content} sent to the server for context
  let currentChatId = null;
  let inFlight = false;

  const CATEGORIES = window.__CATEGORIES__ || [];

  /* ---------- minimal markdown renderer (headers, bold, italics, lists) ---------- */
  function renderMarkdown(text) {
    const escaped = text
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");

    const lines = escaped.split("\n");
    let html = "";
    let inList = false;
    let listType = null;

    function closeList() {
      if (inList) {
        html += listType === "ol" ? "</ol>" : "</ul>";
        inList = false;
        listType = null;
      }
    }

    for (let raw of lines) {
      const line = raw.trim();

      const headerMatch = line.match(/^(#{1,4})\s+(.*)/);
      const olMatch = line.match(/^\d+[.)]\s+(.*)/);
      const ulMatch = line.match(/^[-*]\s+(.*)/);

      if (headerMatch) {
        closeList();
        const level = Math.min(headerMatch[1].length + 1, 4);
        html += `<h${level}>${inlineFormat(headerMatch[2])}</h${level}>`;
      } else if (olMatch) {
        if (!inList || listType !== "ol") { closeList(); html += "<ol>"; inList = true; listType = "ol"; }
        html += `<li>${inlineFormat(olMatch[1])}</li>`;
      } else if (ulMatch) {
        if (!inList || listType !== "ul") { closeList(); html += "<ul>"; inList = true; listType = "ul"; }
        html += `<li>${inlineFormat(ulMatch[1])}</li>`;
      } else if (line === "") {
        closeList();
      } else {
        closeList();
        html += `<p>${inlineFormat(line)}</p>`;
      }
    }
    closeList();
    return html;
  }

  function inlineFormat(str) {
    return str
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/\*(.+?)\*/g, "<em>$1</em>");
  }

  /* ---------- message rendering ---------- */
  function addMessage(role, content, { markdown = false } = {}) {
  entryCount += 1;

  const wrap = document.createElement("div");
  wrap.className = "msg " + (role === "user" ? "msg-user" : "msg-assistant");

  const tag = document.createElement("span");
  tag.className = "msg-tag";
  tag.textContent = `ENTRY ${String(entryCount).padStart(2, "0")} · ${
    role === "user" ? "YOU" : "ASSISTANT"
  }`;

  const body = document.createElement("div");
  body.className = "msg-body";

  if (markdown) {
    body.innerHTML = renderMarkdown(content);
  } else {
    body.textContent = content;
  }

  wrap.appendChild(tag);
  wrap.appendChild(body);

  // Footer
  const footer = document.createElement("div");
  footer.className = "msg-footer";

  // Timestamp
  const time = document.createElement("span");
  time.className = "msg-time";

  time.textContent = new Date().toLocaleTimeString([], {
    hour: "2-digit",
    minute: "2-digit",
  });

  footer.appendChild(time);

  // Copy button (assistant messages only)
  if (role === "assistant") {
    const copyBtn = document.createElement("button");

    copyBtn.className = "copy-btn";
    copyBtn.type = "button";
    copyBtn.textContent = "📋 Copy";

    copyBtn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(content);

        copyBtn.textContent = "✅ Copied";

        setTimeout(() => {
          copyBtn.textContent = "📋 Copy";
        }, 2000);

      } catch (err) {
        console.error(err);
      }
    });

    footer.appendChild(copyBtn);
  }

  wrap.appendChild(footer);

  chatLog.appendChild(wrap);

  chatLog.scrollTop = chatLog.scrollHeight;

  return wrap;
}

  function addTypingIndicator() {
    const wrap = document.createElement("div");
    wrap.className = "msg msg-assistant msg-typing";
    wrap.id = "typing-indicator";
    const body = document.createElement("div");
    body.className = "msg-body";
    body.textContent = "Reviewing the relevant law…";
    wrap.appendChild(body);
    chatLog.appendChild(wrap);
    chatLog.scrollTop = chatLog.scrollHeight;
  }

  function removeTypingIndicator() {
    const el = document.getElementById("typing-indicator");
    if (el) el.remove();
  }

  /* ---------- sending messages ---------- */
  async function sendMessage(text) {
    if (inFlight || !text.trim()) return;
    inFlight = true;
    sendBtn.disabled = true;

    addMessage("user", text);
    history.push({ role: "user", content: text });
    addTypingIndicator();

    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ chat_id: currentChatId, message: text, history: history.slice(0, -1) }),
      });
      const data = await res.json();
      currentChatId = data.chat_id;
      removeTypingIndicator();

      if (!res.ok) {
        addMessage("assistant", data.error || "Something went wrong. Please try again.");
        return;
      }
      addMessage("assistant", data.reply, { markdown: true });
      history.push({ role: "assistant", content: data.reply });
    } catch (err) {
      removeTypingIndicator();
      addMessage("assistant", "Couldn't reach the server. Please check your connection and try again.");
    } finally {
      inFlight = false;
      sendBtn.disabled = false;
    }
  }

  chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    const text = chatInput.value;
    chatInput.value = "";
    chatInput.style.height = "auto";
    sendMessage(text);
  });

  chatInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      chatForm.requestSubmit();
    }
  });

  chatInput.addEventListener("input", () => {
    chatInput.style.height = "auto";
    chatInput.style.height = Math.min(chatInput.scrollHeight, 160) + "px";
  });

  /* ---------- sidebar: topic buttons swap sample questions ---------- */
  document.querySelectorAll(".topic-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".topic-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");

      const topicId = btn.dataset.topic;
      const category = CATEGORIES.find((c) => c.id === topicId);
      if (!category) return;

      sampleList.innerHTML = "";
      category.sample_questions.forEach((q) => {
        const li = document.createElement("li");
        const b = document.createElement("button");
        b.type = "button";
        b.className = "sample-q";
        b.textContent = q;
        b.addEventListener("click", () => sendMessage(q));
        li.appendChild(b);
        sampleList.appendChild(li);
      });
    });
  });

  /* ---------- sample question clicks (initial render) ---------- */
  document.querySelectorAll(".sample-q").forEach((btn) => {
    btn.addEventListener("click", () => sendMessage(btn.textContent));
  });

  chatInput.focus();
})();
