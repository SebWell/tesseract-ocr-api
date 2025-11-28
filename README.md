# 🔍 Tesseract OCR API

API REST simple pour extraire du texte depuis des images avec Tesseract.

## 🚀 Déploiement rapide sur Coolify

1. Créez un nouveau projet "Public Repository" dans Coolify
2. Entrez l'URL de ce repo
3. Coolify détectera automatiquement le Dockerfile
4. Déployez !

## 📡 Endpoints

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Informations sur l'API |
| GET | `/health` | État de santé du service |
| GET | `/languages` | Langues disponibles |
| POST | `/ocr` | **Extraction de texte** |

## 💡 Utilisation

### Avec un fichier image (multipart/form-data)

```bash
curl -X POST \
  -F "image=@mon_document.png" \
  -F "lang=fra" \
  http://votre-url/ocr
```

### Avec une image en Base64 (JSON)

```bash
curl -X POST \
  -H "Content-Type: application/json" \
  -d '{"image": "BASE64_DE_VOTRE_IMAGE"}' \
  http://votre-url/ocr
```

### Paramètres optionnels

| Paramètre | Description | Défaut |
|-----------|-------------|--------|
| `lang` | Langue(s) OCR (fra, eng, fra+eng) | `fra+eng` |
| `psm` | Page Segmentation Mode (0-13) | `3` |

## 📋 Réponse

```json
{
  "success": true,
  "text": "Le texte extrait de l'image...",
  "language": "fra+eng",
  "confidence": 92.5,
  "words_count": 42
}
```

## 🌍 Ajouter des langues

Modifiez le `Dockerfile` pour ajouter d'autres langues :

```dockerfile
RUN apt-get install -y \
    tesseract-ocr-fra \
    tesseract-ocr-eng \
    tesseract-ocr-deu \  # Allemand
    tesseract-ocr-spa \  # Espagnol
    tesseract-ocr-ita    # Italien
```

Liste complète : [Tesseract Languages](https://tesseract-ocr.github.io/tessdoc/Data-Files-in-different-versions.html)

## 🔧 Variables d'environnement

| Variable | Description | Défaut |
|----------|-------------|--------|
| `PORT` | Port d'écoute | `5000` |
| `OCR_LANG` | Langue par défaut | `fra+eng` |

## 📦 Développement local

```bash
# Construire l'image
docker build -t tesseract-ocr-api .

# Lancer le container
docker run -p 5000:5000 tesseract-ocr-api

# Tester
curl http://localhost:5000/health
```

## 📄 Licence

MIT
