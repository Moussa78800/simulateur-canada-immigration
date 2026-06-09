import streamlit as st

# Configuration de la page
st.set_page_config(page_title="Simulateur Immigration Canada", page_icon="🇨🇦", layout="centered")

st.title("🇨🇦 Simulateur de Profil d'Immigration Canadienne")
st.markdown("*Outil éducatif simplifié inspiré des critères d'IRCC. Ne remplace pas un avis juridique officiel.*")

# Création des onglets
tab1, tab2 = st.tabs(["👨‍💼 Travailleur Qualifié (Entrée Express)", "🎓 Étudiant International"])

# ==========================================
# ONGLET 1 : TRAVAILLEUR QUALIFIÉ
# ==========================================
with tab1:
    st.header("Évaluation du profil Travailleur")
    
    col1, col2 = st.columns(2)
    with col1:
        w_age = st.number_input("Âge", min_value=18, max_value=65, value=28)
        w_edu = st.selectbox("Niveau d'études le plus élevé", 
                             ["Secondaire", "Diplôme d'études collégiales (DEC/Technique)", "Licence (Bachelor)", "Master ou Doctorat"])
        w_lang = st.selectbox("Niveau de langue (CLB/NCLC)", 
                              ["Débutant (CLB 4 et moins)", "Intermédiaire (CLB 5-6)", "Avancé (CLB 7-8)", "Très avancé (CLB 9+)", "Bilingue avancé (Fr + Ang)"])
    with col2:
        w_exp = st.selectbox("Expérience professionnelle (métiers TEER 0-3)", 
                             ["Aucune", "1 à 2 ans (à l'étranger)", "3 ans et plus (à l'étranger)", "1 à 2 ans (au Canada)", "3 ans et plus (au Canada)"])
        w_offre = st.selectbox("Offre d'emploi validée (avec EIMT/LMIA)", ["Non", "Oui"])
        w_adapt = st.selectbox("Adaptabilité (Conjoint qualifié ou études antérieures au Canada)", ["Non", "Oui"])

    if st.button("Évaluer mon profil Travailleur", type="primary", use_container_width=True):
        score = 0
        details = []

        # Calcul des points (Logique simplifiée IRCC)
        if 18 <= w_age <= 29: score += 20; details.append("✅ Âge optimal (+20)")
        elif 30 <= w_age <= 35: score += 15; details.append("🟡 Âge bon (+15)")
        else: score += 5; details.append("🔴 Âge impact réduit (+5)")

        if "Master" in w_edu or "Doctorat" in w_edu: score += 25; details.append("✅ Éducation: Master/Doctorat (+25)")
        elif "Licence" in w_edu: score += 20; details.append("✅ Éducation: Licence (+20)")
        elif "Collégiales" in w_edu: score += 15; details.append("🟡 Éducation: Technique (+15)")
        else: score += 5; details.append("🔴 Éducation: Secondaire (+5)")

        if "Bilingue" in w_lang: score += 25; details.append("✅ Langue: Bilingue (Atout majeur IRCC) (+25)")
        elif "Très avancé" in w_lang: score += 20; details.append("✅ Langue: Très avancé (+20)")
        elif "Avancé" in w_lang: score += 15; details.append("🟡 Langue: Avancé (+15)")
        else: score += 5; details.append("🔴 Langue: Intermédiaire/Débutant (+5)")

        if "3 ans et plus (au Canada)" in w_exp: score += 20; details.append("✅ Expérience: 3+ ans au Canada (+20)")
        elif "3 ans et plus (à l'étranger)" in w_exp: score += 15; details.append("✅ Expérience: 3+ ans étranger (+15)")
        elif "1 à 2 ans" in w_exp and "Canada" in w_exp: score += 10; details.append("🟡 Expérience: 1-2 ans Canada (+10)")
        elif "1 à 2 ans" in w_exp: score += 5; details.append("🟡 Expérience: 1-2 ans étranger (+5)")
        else: details.append("🔴 Expérience: Aucune (0)")

        if w_offre == "Oui": score += 20; details.append("✅ Offre d'emploi validée (+20)")
        else: details.append("🔴 Pas d'offre d'emploi (0)")

        if w_adapt == "Oui": score += 10; details.append("✅ Facteurs d'adaptabilité (+10)")
        else: details.append("🟡 Adaptabilité standard (0)")

        # Affichage du résultat
        st.divider()
        if score >= 75:
            st.success(f"✅ EXCELLENTES CHANCES (Score : {score}/100)")
        elif score >= 50:
            st.warning(f"⚠️ CHANCES MODÉRÉES (Score : {score}/100)")
        else:
            st.error(f"❌ CHANCES FAIBLES (Score : {score}/100)")
        
        st.markdown("**Détail du calcul :**\n" + "\n".join(details))
        st.info("💡 *Conseil : Les tirages récents d'IRCC favorisent massivement les candidats bilingues (français) et les métiers STEM/santé.*")

# ==========================================
# ONGLET 2 : ÉTUDIANT INTERNATIONAL
# ==========================================
with tab2:
    st.header("Évaluation du profil Étudiant")
    
    col1, col2 = st.columns(2)
    with col1:
        s_age = st.number_input("Âge", min_value=17, max_value=60, value=22)
        s_edu = st.selectbox("Niveau d'études actuel", ["Secondaire", "Diplôme technique / DEC", "Licence (Bachelor)", "Master ou Doctorat"])
        s_lang = st.selectbox("Niveau de langue (pour l'admission)", ["Débutant", "Intermédiaire (ex: IELTS 5.5-6.0)", "Avancé (ex: IELTS 6.5+ / TEF B2+)"])
    with col2:
        s_estab = st.selectbox("Type d'établissement d'admission", 
                               ["Université publique / Cégep (EED/DLI)", "Collège privé avec diplôme reconnu (EED/DLI)", "Établissement non désigné ou privé non reconnu"])
        s_fonds = st.number_input("Preuve de fonds disponible (en $ CAD)", min_value=0, value=25000, step=1000)
        s_coh = st.selectbox("Cohérence du projet d'études", ["Très cohérent (suite logique du parcours)", "Changement de carrière bien justifié", "Peu cohérent / Non justifié"])

    if st.button("Évaluer mon profil Étudiant", type="primary", use_container_width=True):
        score = 0
        details = []

        if 17 <= s_age <= 25: score += 20; details.append("✅ Âge: Profil typique étudiant (+20)")
        elif 26 <= s_age <= 30: score += 15; details.append("🟡 Âge: Acceptable (+15)")
        elif 31 <= s_age <= 35: score += 10; details.append("🟠 Âge: Nécessite projet très solide (+10)")
        else: score += 5; details.append("🔴 Âge: Risque de refus accru (+5)")

        if "Master" in s_edu or "Doctorat" in s_edu: score += 15; details.append("✅ Éducation actuelle: Niveau élevé (+15)")
        elif "Licence" in s_edu or "technique" in s_edu or "DEC" in s_edu: score += 10; details.append("🟡 Éducation actuelle: Licence/Technique (+10)")
        else: score += 5; details.append("🔴 Éducation actuelle: Secondaire (+5)")

        if "Avancé" in s_lang: score += 20; details.append("✅ Langue: Avancé (+20)")
        elif "Intermédiaire" in s_lang: score += 10; details.append("🟡 Langue: Intermédiaire (+10)")
        else: details.append("🔴 Langue: Débutant (Risque de refus) (0)")

        if "publique" in s_estab or "Cégep" in s_estab: score += 20; details.append("✅ Établissement: Public/EED (Haute crédibilité) (+20)")
        elif "privé avec diplôme reconnu" in s_estab: score += 15; details.append("🟡 Établissement: Privé reconnu/EED (+15)")
        else: details.append("🔴 Établissement: Non désigné (Risque de refus) (0)")

        if s_fonds >= 25000: score += 15; details.append("✅ Fonds: Largement suffisants (>25k $ CAD) (+15)")
        elif 20000 <= s_fonds < 25000: score += 10; details.append("🟡 Fonds: Suffisants (20k-25k $ CAD) (+10)")
        elif 15000 <= s_fonds < 20000: score += 5; details.append("🟠 Fonds: Limités (+5)")
        else: details.append("🔴 Fonds: Insuffisants selon normes IRCC (0)")

        if "Très cohérent" in s_coh: score += 10; details.append("✅ Projet: Très cohérent (+10)")
        elif "bien justifié" in s_coh: score += 5; details.append("🟡 Projet: Changement justifié (+5)")
        else: details.append("🔴 Projet: Peu cohérent (Motif fréquent de refus) (0)")

        # Affichage du résultat
        st.divider()
        if score >= 75:
            st.success(f"✅ EXCELLENTES CHANCES (Score : {score}/100)")
        elif score >= 50:
            st.warning(f"⚠️ CHANCES MODÉRÉES (Score : {score}/100)")
        else:
            st.error(f"❌ CHANCES FAIBLES (Score : {score}/100)")
        
        st.markdown("**Détail du calcul :**\n" + "\n".join(details))
        st.info("💡 *Conseil : La cohérence du projet d'études est le motif #1 de refus des permis d'études par IRCC. Assurez-vous que l'établissement est un EED/DLI.*")