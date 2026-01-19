
import sys
from . import ui

try:
    import qrcode
    import io
except ImportError:
    qrcode = None

def print_qr(url):
    if not qrcode:
        ui.warn("QR requires 'qrcode' library. Install it with pip install qrcode.")
        return

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=1,
        border=1,
    )
    qr.add_data(url)
    qr.make(fit=True)
    
    # We use io.StringIO to capture print output if we used print_ascii
    # But print_ascii writes to stdout.
    # We want it clean.
    print()
    # tty param is for printing using ANSI colors if supported.
    # stdout parameter passes the stream.
    qr.print_ascii(tty=True)
    print()
