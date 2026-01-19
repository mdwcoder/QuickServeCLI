
import os
import socket
import sys
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from . import ui

def get_ip_address():
    try:
        # Connect to an external server to get the local interface IP (no data sent)
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def check_port(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('localhost', port)) != 0

def select_port(start_port, auto=False):
    port = start_port
    while True:
        if check_port(port):
            return port
        
        if auto:
            port += 1
            continue
        
        ui.warn(f"Port {port} is busy.")
        choice = input(f"   Use port {port + 1}? [Y/n] ").strip().lower()
        if choice in ('', 'y', 'yes'):
            port += 1
        else:
            ui.error("Operation cancelled by user.", exit_code=1)

def run_server(directory, port, public_mode=False, qr_mode=False, tunnel_url=None):
    # Change to directory
    try:
        os.chdir(directory)
    except FileNotFoundError:
        ui.error(f"Directory not found: {directory}")

    # Handler with clean logs (override log_message to nothing)
    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, format, *args):
            pass # No noise
    
    # Or maybe we want some logs? Prompt says "Sin logs técnicos".
    # Just quiet is better.
    
    handler = QuietHandler
    
    try:
        httpd = ThreadingHTTPServer(("", port), handler)
    except OSError as e:
        ui.error(f"Could not bind to port {port}: {e}")
        return

    # Print Info
    ui.print_header()
    ui.print_kv("Serving", directory)
    
    local_url = f"http://localhost:{port}"
    lan_ip = get_ip_address()
    lan_url = f"http://{lan_ip}:{port}"
    
    ui.print_kv("Local", local_url, ui.GREEN)
    ui.print_kv("Network", lan_url, ui.GREEN)
    
    # Public URL is printed below if available

    
    if tunnel_url:
        ui.print_kv("Public", tunnel_url, ui.CYAN)

    if qr_mode:
        # Determine which URL to QR
        # Prompt: "Si está activo --public: El QR apunta a la URL pública. Si no: Apunta a la URL LAN"
        target_url = tunnel_url if tunnel_url else lan_url
        from . import qr
        qr.print_qr(target_url)

    ui.info("Press Ctrl+C to stop")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print() # Newline
        ui.info("Stopping server...")
        httpd.shutdown()
        ui.success("Server stopped.")
