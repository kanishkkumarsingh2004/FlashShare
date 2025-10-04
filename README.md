# FlashShare ⚡ — Instant, In-Memory File Sharing

<p align="center">
  <img src="./img/sender.png" alt="Sender Page" width="400" style="margin: 0 20px;"/>
  <img src="./img/receiver.png" alt="Receiver Page" width="400" style="margin: 0 20px;"/>
</p>

FlashShare is a blazing-fast, session-based web app for sharing files and folders instantly over the internet. All files are kept only in server memory—never written to disk—ensuring both privacy and speed. Sessions are temporary and access-controlled.

---

## ✨ Key Features

- **Real-Time, Session-Based Sharing:** One sender can share files with multiple receivers, granting access in real time.
- **In-Memory Storage:** Files and folder structures are stored exclusively in RAM (`io.BytesIO`), never touching disk.
- **Secure, Temporary Access:** Each session uses a unique, expiring 6-digit code for access control.
- **Full Upload Support:** Upload individual files or entire folders (with directory structure preserved).
- **Instant Approvals:** Receivers must request access; sender approves via Socket.IO before download links appear.
- **Flexible Downloads:** Receivers can download files individually or as a single ZIP (created in-memory).
- **Modern UI:** Responsive, intuitive interface built with Tailwind CSS.

---

## 💻 Tech Stack

| Component   | Technology         | Role                                         |
|-------------|--------------------|----------------------------------------------|
| Backend     | Python, Flask      | Server logic and routing                     |
| Realtime    | Flask-SocketIO     | Bidirectional requests/approvals             |
| Storage     | io.BytesIO         | In-memory file storage (no disk writes)      |
| Frontend    | HTML, Tailwind CSS | Structure, styling, responsive design        |
| Compression | zipfile            | In-memory ZIP generation for bulk download   |

---

## 🚀 Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/kanishkkumarsingh2004/FlashShare
   cd file-name
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server**
   ```bash
   python app.py
   ```
   The app will be available at [http://0.0.0.0:5000](http://0.0.0.0:5000).

---

### 🌐 Share Globally (Optional)

To share files outside your local network, use a public deployment or [ngrok](https://ngrok.com/):
