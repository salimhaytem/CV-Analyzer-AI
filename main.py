import openai
import pdfplumber

# Configuration
openai.api_key = "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"

# --- Extraction du texte du CV ---
def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text() + "\n"
    return text

# --- Analyse IA ---
def analyze_cv(cv_text, poste):
    prompt = f"""
Tu es un expert en recrutement. Analyse ce CV et évalue-le selon ces critères :
- Pertinence par rapport au poste '{poste}'
- Clarté et structure
- Compétences techniques
- Expérience et cohérence du parcours
- Langue et présentation

Donne :
1. Une note sur 20.
2. Un rapport complet (forces, faiblesses, recommandations).
3. Un score de compatibilité avec le poste en %.
Voici le contenu du CV :
{cv_text}
"""
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.4
    )
    return response.choices[0].message.content

# --- Programme principal ---
if __name__ == "__main__":
    print("=== Analyse de CV avec IA ===")
    cv_path = input("Entrez le chemin du fichier CV (ex: data/cv.pdf) : ")
    poste = input("Entrez le poste que vous visez (ex: Data Analyst, Développeur Python...) : ")

    print("\n📄 Lecture du CV...")
    cv_text = extract_text_from_pdf(cv_path)

    print("\n🤖 Analyse en cours via OpenAI...")
    rapport = analyze_cv(cv_text, poste)

    # Sauvegarder le rapport
    with open("rapport_cv.txt", "w", encoding="utf-8") as f:
        f.write(rapport)

    print("\n✅ Rapport généré : rapport_cv.txt")
    print("\nRésumé :\n", rapport[:500], "...")
