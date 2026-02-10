# Basic Chat App (No AI) – FastAPI
# Features: user messages, stored history, clean UI
# Run: python main.py

print("Starting application...")

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import sqlite3
from datetime import datetime

print("Imports complete")
app = FastAPI()
print("FastAPI app created")
templates = Jinja2Templates(directory="templates")

# ---------------- Database ----------------
conn = sqlite3.connect("chat.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    message TEXT,
    timestamp TEXT
)
""")
conn.commit()

# ---------------- Routes ----------------
@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    cursor.execute("SELECT username, message, timestamp FROM messages ORDER BY id ASC")
    messages = cursor.fetchall()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "messages": messages
    })

@app.post("/send")
def send_message(username: str = Form(...), message: str = Form(...)):
    cursor.execute(
        "INSERT INTO messages (username, message, timestamp) VALUES (?, ?, ?)",
        (username, message, datetime.now().strftime("%H:%M"))
    )
    conn.commit()
    return RedirectResponse("/", status_code=303)

# ---------------- Run ----------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)


# -----------------------------
# Create folder: templates/
# Create file: templates/index.html
# -----------------------------

"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<title>Basic Chat App</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;500;700&display=swap" rel="stylesheet">
<style>
body {
  font-family: Inter, sans-serif;
  background: radial-gradient(circle at top, #020617, #000);
  color: #e5e7eb;
  margin: 0;
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
}
.chat-container {
  width: 420px;
  height: 600px;
  background: rgba(2,6,23,.95);
  border-radius: 20px;
  box-shadow: 0 30px 60px rgba(0,0,0,.8);
  display: flex;
  flex-direction: column;
}
.header {
  padding: 18px;
  font-weight: 700;
  font-size: 1.2rem;
  border-bottom: 1px solid #1e293b;
}
.messages {
  flex: 1;
  padding: 18px;
  overflow-y: auto;
}
.msg {
  margin-bottom: 14px;
  padding: 12px 14px;
  border-radius: 14px;
  max-width: 80%;
}
.user {
  background: #6366f1;
  margin-left: auto;
  color: white;
}
.other {
  background: #020617;
  border: 1px solid #1e293b;
}
.meta {
  font-size: 0.7rem;
  opacity: 0.6;
  margin-top: 4px;
}
form {
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 14px;
  border-top: 1px solid #1e293b;
}
input, button {
  padding: 12px;
  border-radius: 12px;
  border: none;
  font-size: 14px;
}
input {
  background: #020617;
  border: 1px solid #1e293b;
  color: white;
}
button {
  background: #22c55e;
  color: #022c22;
  font-weight: 700;
  cursor: pointer;
}
button:hover { background: #16a34a; }
</style>
</head>
<body>
<div class="chat-container">
  <div class="header">💬 Basic Chat App</div>

  <div class="messages">
    {% for u, m, t in messages %}
      <div class="msg other">
        <strong>{{ u }}</strong>: {{ m }}
        <div class="meta">{{ t }}</div>
      </div>
    {% endfor %}
  </div>

  <form method="post" action="/send">
    <input name="username" placeholder="Your name" required />
    <input name="message" placeholder="Type a message" required />
    <button>Send</button>
  </form>
</div>
</body>
</html>
"""
