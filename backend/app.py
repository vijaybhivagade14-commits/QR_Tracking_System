
from flask import Flask, render_template, request, jsonify, url_for

from qr_generator import generate_qr, validate_url, check_website_availability

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)


@app.route("/")
def home():
    return render_template("index.html")



@app.route("/generate", methods=["POST"])
def generate():

    data = request.json.get("data", "").strip()

    if not data:
        return jsonify({
            "error": "Please enter a URL"
        }), 400

    # Step 1: URL format validation
    if not validate_url(data):
        return jsonify({
            "error": "Invalid URL format!"
        }), 400

    # Step 2: Website availability check
    if not check_website_availability(data):
        return jsonify({
            "error": "Website is unavailable!"
        }), 400

    # Step 3: Generate QR
    filename = generate_qr(data)

    image_url = url_for(
        "static",
        filename=f"qrcodes/{filename}"
    )

    return jsonify({
        "message": "QR Generated Successfully!",
        "image_url": image_url
    })

if __name__ == "__main__":
    app.run(debug=True)
