from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from googletrans import Translator

app = Flask(__name__)
translator = Translator()

# Load Data & Setup AI Engine
try:
    # Read the generated internship.csv
    df = pd.read_csv("internship.csv").fillna('')
    # Weight skills 3x to ensure they are the primary matching factor
    df['combined'] = (df['skills'] + " ") * 3 + df['sector'] + " " + df['location']
    
    vectorizer = TfidfVectorizer(stop_words='english')
    X = vectorizer.fit_transform(df['combined'])
except Exception as e:
    print(f"❌ Error: Could not load internship.csv. {e}")

@app.route("/", methods=["GET","POST"])
def index():
    recommendations = []
    lang = request.form.get("lang", "en")
    
    if request.method == "POST":
        skills = request.form.get("skills", "")
        sector = request.form.get("sector", "")
        location = request.form.get("location", "")
        pref = request.form.get("preference", "skills")

        # 1. AI Vector Matching
        profile = f"{skills} {sector} {location}"
        vec = vectorizer.transform([profile])
        sims = cosine_similarity(vec, X).flatten()

        # 2. Score Normalization (0.0 to 1.0)
        if sims.max() - sims.min() > 0:
            sims = (sims - sims.min()) / (sims.max() - sims.min())
        df["score"] = sims
        
        # 3. Manual Priority Boosting (+0.20 Boost)
        if pref == "location" and location:
            df.loc[df["location"].str.contains(location, case=False, na=False), "score"] += 0.2
        elif pref == "sector" and sector:
            df.loc[df["sector"].str.contains(sector, case=False, na=False), "score"] += 0.2

        # 4. Filter and Process Top 5 Results
        top = df.sort_values(by="score", ascending=False).head(5)
        user_skills_set = set(s.strip().lower() for s in skills.split(","))

        for _, row in top.iterrows():
            intern_skills_set = set(s.strip().lower() for s in row["skills"].split(","))
            matched = list(user_skills_set & intern_skills_set)
            gap = list(intern_skills_set - user_skills_set)

            why = f"Matches your expertise in {', '.join(matched)}" if matched else "Matches your industry interest"
            gap_txt = f"Recommended to learn: {', '.join(gap)}" if gap else "You have the perfect skill set for this role!"

            # Handle Translation for Multilingual UI
            title, sect, loc = row["title"], row["sector"], row["location"]
            if lang != "en":
                try:
                    title = translator.translate(title, dest=lang).text
                    sect = translator.translate(sect, dest=lang).text
                    loc = translator.translate(loc, dest=lang).text
                    why = translator.translate(why, dest=lang).text
                    gap_txt = translator.translate(gap_txt, dest=lang).text
                except:
                    pass # Fallback to English if translation API fails

            recommendations.append({
                "title": title, 
                "sector": sect, 
                "location": loc,
                "match": min(round(row["score"] * 100, 1), 100),
                "why": why, 
                "gap": gap_txt, 
                "apply": row["apply_link"]
            })

    return render_template("index.html", recommendations=recommendations)

if __name__ == "__main__":
    app.run(debug=True)