from flask import Flask, request, jsonify
from ocr_engine import process_ocr
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/ocr", methods=["POST"])
def ocr():
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]

        print("Received file:", file.filename)

        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        print("Saved file at:", filepath)

        result = process_ocr(filepath)

        return jsonify(result)

    except Exception as e:
        import traceback
        print("ERROR OCCURRED:")
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)