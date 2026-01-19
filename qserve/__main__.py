#!/usr/bin/env python3

import argparse
import sys
import os
from . import server
from . import ui
from . import tunnel

def main():
    parser = argparse.ArgumentParser(description="QuickServeCLI", add_help=False)
    
    # Positional: path (optional, default current)
    parser.add_argument("path", nargs="?", default=".", help="Directory to serve")
    
    # Flags
    parser.add_argument("--port", help="Port number or 'auto'", default="8000")
    parser.add_argument("--public", action="store_true", help="Expose via ngrok")
    parser.add_argument("--qr", action="store_true", help="Generate QR code")
    parser.add_argument("--help", "-h", action="help", help="Show help")

    args = parser.parse_args()
    
    # Validate Path
    target_path = os.path.abspath(args.path)
    if not os.path.exists(target_path) or not os.path.isdir(target_path):
        ui.error(f"Invalid path: {target_path}")

    # Port logic
    auto_port = False
    start_port = 8000
    
    if args.port == 'auto':
        auto_port = True
    else:
        try:
            start_port = int(args.port)
        except ValueError:
            ui.error("Port must be a number or 'auto'")

    final_port = server.select_port(start_port, auto=auto_port)
    
    # Public Tunnel Logic
    tunnel_url = None
    if args.public:
        ui.info("Starting ngrok tunnel...")
        tunnel_url = tunnel.start(final_port)
        if not tunnel_url:
            ui.warn("Could not establish public tunnel. Continuing locally.")

    # Start Server
    server.run_server(
        directory=target_path,
        port=final_port,
        public_mode=args.public,
        qr_mode=args.qr,
        tunnel_url=tunnel_url
    )

    # Cleanup is handled by atexit in tunnel module for ngrok
    # Server handles its own KeyboardInterrupt

if __name__ == "__main__":
    main()
