import streamlit as st
# ---- Configuration de la page ----
st.set_page_config(page_title="CV - Insa Goudiaby", layout="wide", page_icon=":mortar_board:")

# ---- Barre latérale pour les informations personnelles ----
with st.sidebar:
    st.title("INSA GOUDIABY")
    st.write("📍 Dakar, Pikine")
    st.write("📞 +221 78 462 94 34")
    st.write("📧 Goudiabyissa777@gmail.com")
    st.write("---")
    st.header("🌍 Langues")
    st.write("Wolof : courant")
    st.write("Français : courant")
    st.write("Anglais : Niveau intermédiaire")
    st.write("---")
    st.header("⚽️ Centres d’intérêt")
    st.write("Football, course à pied, vélo, lecture ")

# ---- Titre et Profil ----
st.title("🎯 Profil")
st.markdown("""
Étudiant en 2ᵉ année de BTS Géomatique au CEDT-G15, motivé, rigoureux et autonome. Maîtrisant les outils SIG, la cartographie numérique et la collecte de données de terrain, passionné par la topographie.
""")

# ---- Compétences ----
st.header("🧭 Compétences Techniques")
st.markdown("""
- **Maîtrise des logiciels SIG comme ArcGIS et QGIS**   
- **Cartographie numérique et création de cartes thématiques**  
- **Base de données** : PostgreSQL  
- **Analyse de données spatiales**  
- **Levée topographique** : GPS, station total 
- **Collecte de données** : Drone, QField 
- **Gestion de bases de données géographiques**
- **Bureautique** : Word, Excel, PowerPoint **
- **Télédétection et traitement d’images satellites**   
""")

# ---- Formation ----
st.header("🎓 Formation")
st.markdown("""
**2026 – Présent**: En cours  
BTS Géomatique – CEDT G15  

**2023**  
Baccalauréat – Lycée de Thiaroye  

**2020**  
BFEM – Zone Franche  
""")