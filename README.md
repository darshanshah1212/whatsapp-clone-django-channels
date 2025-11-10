# 💬 WhatsApp Clone — Django + Channels

A realtime chat web app built using **Django**, **Channels**, and **WebSockets** — designed to mimic WhatsApp’s live messaging feel ⚡  

---

<div align="center">
  <img src="https://cdn-icons-png.flaticon.com/512/733/733585.png" alt="Logo" width="90" height="90">
  <p>
    <img src="https://img.shields.io/badge/Django-5.2-green?logo=django&logoColor=white" alt="Django">
    <img src="https://img.shields.io/badge/Channels-4.0-blue" alt="Channels">
    <img src="https://img.shields.io/badge/WebSocket-Realtime-lightgrey?logo=socketdotio" alt="WebSockets">
    <img src="https://img.shields.io/badge/License-MIT-yellow" alt="License">
  </p>
</div>

---

## 🚀 Overview

This project is a **WhatsApp-style chat clone** built with **Django** and **Channels**, providing realtime two-way communication over **WebSockets** — no page refreshes, just instant messaging.

It’s lightweight, scalable, and a great foundation for building realtime apps (chat, notifications, etc.).

---

## ✨ Features

- ⚡ Realtime chat using WebSockets  
- 🧩 Django Channels integration  
- 💾 Message persistence with SQLite  
- 🔐 Admin panel for managing messages  
- 🚀 ASGI-ready (works with Daphne or Uvicorn)  
- 🔁 Switchable channel layer (In-memory / Redis)  

---

## 🧱 Tech Stack

| Layer | Technology |
|-------|-------------|
| **Backend** | Django 5.2 + Channels |
| **Server** | Daphne (ASGI) |
| **WebSocket Layer** | In-memory / Redis |
| **Database** | SQLite |
| **Frontend** | HTML, CSS, JavaScript |

---

## ⚙️ Installation & Setup

### 1️⃣ Clone this repository
```bash
git clone https://github.com/darshan7024/django-whatsapp-clone.git
cd django-whatsapp-clone/messanger
2️⃣ Create and activate a virtual environment
bash
Copy code
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
# or
.\.venv\Scripts\Activate.ps1   # Windows
3️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Apply migrations
bash
Copy code
python manage.py migrate
5️⃣ Run the development server
bash
Copy code
python manage.py runserver
Then open 👉 http://127.0.0.1:8000

💬 How It Works
Each chat room connects via a WebSocket endpoint:

arduino
Copy code
ws://127.0.0.1:8000/ws/chatting/<room_name>/
The consumer (MyMessenger) handles connect, receive, and send events.

Messages are saved to the database.

JavaScript updates the chat instantly without reloading.

🧠 Example Code
python
Copy code
# consumers.py
class MyMessenger(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f"chat_{self.room_name}"

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()
📁 Folder Structure
Copy code
whatsapp_clone/
└── messanger/
    ├── core/
    │   ├── consumers.py
    │   ├── models.py
    │   ├── views.py
    │   └── templates/
    ├── messanger/
    │   ├── settings.py
    │   ├── asgi.py
    │   ├── urls.py
    │   └── routing.py
    ├── db.sqlite3
    └── manage.py
🔧 Configuration Tips
🟢 Switch to Redis (production)
python
Copy code
CHANNEL_LAYERS = {
  "default": {
    "BACKEND": "channels_redis.core.RedisChannelLayer",
    "CONFIG": {"hosts": [("127.0.0.1", 6379)]},
  },
}
🧾 Environment Variables
Variable	Purpose
DJANGO_SECRET_KEY	Django secret key
DEBUG	True / False
ALLOWED_HOSTS	Allowed domain list

