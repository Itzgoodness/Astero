# 🛸 AI-Mascot Engine (Python & PyQt6)

A transparent, "floating" desktop companion built with Python and PyQt6, remotely controlled via a Python FastAPI brain.

---

## 🛠 Prerequisites

- **Python 3.10+**

---

## 🚀 Getting Started

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Run the Server (The Brain)
In a terminal, start the FastAPI server:
```powershell
python server.py
```

### 3. Run the Mascot
In a separate terminal, launch the desktop mascot:
```powershell
python mascot.py
```

### 4. Control the Mascot
Open your browser to: **[http://localhost:8000](http://localhost:8000)**
- Use the **D-Pad** to move the mascot around your screen.
- Use the **Sequence Player** to program paths (e.g., `UUURRRDDL`).

### 5. Chat with the Server
- While the mascot is running, press `Ctrl + Space` to open a text input box on the mascot.
- Type a message and hit `Enter` to send it to the server. The server will print the message in its console.

---

## 📂 Project Structure

- `mascot.py`: The PyQt6 desktop companion.
- `server.py`: The FastAPI server (The Brain).
- `assets/`: Contains the mascot GIF (`mascot.gif`).
- `requirements.txt`: Python dependencies (FastAPI, uvicorn, PyQt6, pynput).

---

## 📡 Technical Details

- **IPC Protocol:** UDP Sockets.
  - Server -> Mascot: Port `5005` (Commands: `U`, `D`, `L`, `R`)
  - Mascot -> Server: Port `8001` (Text messages, e.g. `MSG:Hello`)
- **Transparency:** The PyQt6 engine uses `Qt.WindowType.FramelessWindowHint` and `Qt.WidgetAttribute.WA_TranslucentBackground` to create a "ghost" effect on the desktop.
- **Global Hotkeys:** Uses `pynput` to listen for the `Ctrl + Space` shortcut to toggle the mascot's input box.

---

## 📝 Notes
- **Closing the Mascot:** You will need to close the terminal running the mascot or kill the process to stop it.
