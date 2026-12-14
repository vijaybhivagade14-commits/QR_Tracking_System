
import qrcode
from pathlib import Path
from urllib.parse import urlparse
import re


def validate_url(url):

    parsed_url = urlparse(url)

    if parsed_url.scheme not in ["http", "https"]:
        return False

    if not parsed_url.netloc:
        return False

    if "." not in parsed_url.netloc:
        return False

    return True

def create_filename(data):

    parsed_url = urlparse(data)

    if parsed_url.netloc:
        name = parsed_url.netloc.replace("www.", "")
        name = name.split(".")[0]
    else:
        name = data

    name = re.sub(r"[^a-zA-Z0-9]+", "-", name)

    return f"{name.strip('-').lower()}.png"


def generate_qr(data):

    # QR image save karne ka folder
    output_folder = (
        Path(__file__).resolve().parent.parent
        / "frontend"
        / "static"
        / "qrcodes"
    )

    output_folder.mkdir(parents=True, exist_ok=True)

    # Filename generate karna
    filename = create_filename(data)

    # QR Code generate karna
    qr = qrcode.make(data)

    # QR image save karna
    file_path = output_folder / filename
    qr.save(file_path)

    return filename
