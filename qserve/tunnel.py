
import shutil
import subprocess
import time
import json
import urllib.request
import urllib.error
import atexit
import os

from . import ui

_ngrok_process = None

def is_installed():
    return shutil.which("ngrok") is not None

def start(port):
    global _ngrok_process
    if not is_installed():
        ui.info("ngrok not found. Public URL skipped.")
        return None

    # Check if ngrok is already running independently?
    # We will try to start our own tunnel or session.
    # To avoid conflict with existing ngrok processes, we might just try.
    # But usually 'ngrok http PORT' is what we want.
    
    try:
        # Start ngrok in background
        # We redirect stdout/stderr to avoid noise
        _ngrok_process = subprocess.Popen(
            ["ngrok", "http", str(port)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        
        # Wait for it to initialize
        attempts = 0
        while attempts < 10:
            time.sleep(1)
            try:
                with urllib.request.urlopen("http://127.0.0.1:4040/api/tunnels") as response:
                    data = json.load(response)
                    tunnels = data.get("tunnels", [])
                    if tunnels:
                        # Find the https tunnel
                        for t in tunnels:
                            if t.get("proto") == "https":
                                return t.get("public_url")
            except Exception:
                pass
            attempts += 1
            
        ui.warn("ngrok started but could not retrieve URL from API.")
        return None
        
    except Exception as e:
        ui.warn(f"Failed to start ngrok: {e}")
        return None

def stop():
    global _ngrok_process
    if _ngrok_process:
        _ngrok_process.terminate()
        _ngrok_process = None

atexit.register(stop)
