"""
API OCR avec Tesseract
Endpoint simple pour extraire du texte depuis des images
"""

from flask import Flask, request, jsonify
from PIL import Image
import pytesseract
import io
import base64
import os

app = Flask(__name__)

# Langues disponibles (français + anglais par défaut)
DEFAULT_LANG = os.getenv("OCR_LANG", "fra+eng")


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "service": "Tesseract OCR API",
        "version": "1.0.0",
        "endpoints": {
            "/ocr": "POST - Envoyer une image pour extraction de texte",
            "/health": "GET - Vérifier l'état du service",
            "/languages": "GET - Lister les langues disponibles"
        }
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "engine": "tesseract"})


@app.route("/languages", methods=["GET"])
def languages():
    """Liste les langues installées"""
    try:
        langs = pytesseract.get_languages()
        return jsonify({"languages": langs})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/ocr", methods=["POST"])
def ocr():
    """
    Extrait le texte d'une image
    
    Accepte:
    - multipart/form-data avec fichier 'image'
    - JSON avec 'image' en base64
    
    Paramètres optionnels:
    - lang: langue(s) pour l'OCR (défaut: fra+eng)
    - psm: Page Segmentation Mode (défaut: 3)
    """
    try:
        # Récupérer la langue
        lang = request.form.get("lang") or request.args.get("lang") or DEFAULT_LANG
        psm = request.form.get("psm") or request.args.get("psm") or "3"
        
        # Récupérer l'image
        image = None
        
        # Option 1: Fichier uploadé
        if "image" in request.files:
            file = request.files["image"]
            image = Image.open(file.stream)
        
        # Option 2: Base64 dans JSON
        elif request.is_json and "image" in request.json:
            image_data = request.json["image"]
            # Retirer le préfixe data:image si présent
            if "," in image_data:
                image_data = image_data.split(",")[1]
            image_bytes = base64.b64decode(image_data)
            image = Image.open(io.BytesIO(image_bytes))
        
        else:
            return jsonify({
                "error": "Aucune image fournie",
                "usage": "Envoyez une image via 'image' (multipart) ou en base64 (JSON)"
            }), 400
        
        # Configuration Tesseract
        config = f"--psm {psm}"
        
        # Extraction du texte
        text = pytesseract.image_to_string(image, lang=lang, config=config)
        
        # Données supplémentaires (optionnel)
        data = pytesseract.image_to_data(image, lang=lang, config=config, output_type=pytesseract.Output.DICT)
        
        # Calculer la confiance moyenne
        confidences = [int(c) for c in data["conf"] if int(c) > 0]
        avg_confidence = sum(confidences) / len(confidences) if confidences else 0
        
        return jsonify({
            "success": True,
            "text": text.strip(),
            "language": lang,
            "confidence": round(avg_confidence, 2),
            "words_count": len([w for w in data["text"] if w.strip()])
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
