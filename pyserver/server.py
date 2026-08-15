import sys
import socket
import os
import asyncio
import threading
import subprocess
import platform
from datetime import datetime
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import file_operations 

app = FastAPI(title="Mascot Controller")

UDP_IP = "127.0.0.1"
UDP_PORT = 5005

def send_to_mascot(cmd: str):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.sendto(cmd.encode(), (UDP_IP, UDP_PORT))

def reveal_and_highlight(path):
    curr_os = platform.system()
    abs_path = os.path.abspath(path)
    try:
        if curr_os == "Windows":
            subprocess.run(['explorer', '/select,', os.path.normpath(abs_path)])
        elif curr_os == "Darwin": 
            subprocess.run(['open', '-R', abs_path])
        else: 
            subprocess.run(['xdg-open', os.path.dirname(abs_path)])
    except Exception as e:
        print(f"Failed to highlight: {e}")

@app.get("/", response_class=HTMLResponse)
async def index():
    return "<h1>Mascot Server Active</h1>"

@app.get("/move/{direction}")
async def move_mascot(direction: str):
    send_to_mascot(direction.upper())
    return {"status": "sent"}

def mascot_listener():
    listen_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    listen_sock.bind(("127.0.0.1", 8001))
    print("Server listening for Mascot commands...")
    
    while True:
        data, _ = listen_sock.recvfrom(1024)
        message = data.decode().strip()
        if message.startswith("MSG:"): 
            message = message[4:]
        
        msg_lower = message.lower()
        if msg_lower.startswith("search:"):
            query = message[7:].strip()
            try:
                # Perform search
                all_results = file_operations.search_file_partial(query)
                
                # Filter for Prefix Matching only
                # We check if the actual filename starts with the query
                filtered = [
                    path for path in all_results 
                    if os.path.basename(path).lower().startswith(query.lower())
                ]

                if filtered:
                    # Sort by length so the shortest/most exact match comes first
                    filtered.sort(key=len)
                    reveal_and_highlight(filtered[0])
                    print(f"✅ Match Found: {os.path.basename(filtered[0])}")
                else:
                    print(f"❌ No file starts with '{query}'")
            except Exception as e:
                print(f"⚠️ Search error: {e}")

if __name__ == "__main__":
    import uvicorn
    threading.Thread(target=mascot_listener, daemon=True).start()
    uvicorn.run(app, host="0.0.0.0", port=8000)