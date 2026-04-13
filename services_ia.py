import requests
import json
import re

with open("config.json") as f:
    config = json.load(f)

API_KEY = config["GEMINI_API_KEY"]

def extract_json(text):
    """Extraire uniquement la partie JSON de la réponse"""
    match = re.search(r'\[.*\]', text, re.DOTALL)
    if match:
        return match.group(0)
    return None

def generate_quiz(content):
    prompt = f"""
Tu es un générateur de QCM.

À partir du texte suivant :

{content}

Génère EXACTEMENT 3 questions QCM en JSON pur, sans explication, sans texte avant ou après.

[
  {{
    "question": "texte",
    "options": ["A", "B", "C"],
    "answer": "A"
  }}
]
"""

    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"

    try:
        response = requests.post(
            url,
            params={"key": API_KEY},
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=15
        )

        response_json = response.json()
        print("====== REPONSE COMPLETE API ======")
        print(json.dumps(response_json, indent=2, ensure_ascii=False))
        print("==================================")

        # Vérification explicite avant d'accéder aux clés
        if "candidates" not in response_json:
            error_msg = response_json.get("error", {}).get("message", "Réponse inattendue")
            return {"error": "Erreur API Gemini", "details": error_msg}

        text = response_json["candidates"][0]["content"]["parts"][0]["text"]

        json_text = extract_json(text)
        if json_text:
            return json.loads(json_text)
        else:
            return {"error": "Réponse IA invalide", "details": text}

    except Exception as e:
        return {"error": "Erreur IA", "details": str(e)}