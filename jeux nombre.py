import streamlit as st
import random

st.set_page_config(page_title="Jeu du Nombre Secret", page_icon="🎮")

# 1. Préparation du nombre secret
if 'nombre_secret' not in st.session_state:
    st.session_state.nombre_secret = random.randint(1, 10)
if 'message' not in st.session_state:
    st.session_state.message = ""

# 2. La fonction qui vérifie instantanément
def verifier():
    # On récupère l'essai depuis la zone de saisie
    essai = st.session_state.mon_essai
    if essai < st.session_state.nombre_secret:
        st.session_state.message = "Et non! C'est plus haut!"
    elif essai > st.session_state.nombre_secret:
        st.session_state.message = "Et non! C'est plus bas!"
    else:
        st.session_state.message = "BRAVOOO! "
        st.balloons()
        st.session_state.nombre_secret = random.randint(1, 10)

# 3. L'interface
st.title("Mini jeu by Claire")

# Ici, 'key' et 'on_change' permettent de réagir dès qu'on fait "Entrée" une seule fois
st.number_input("Trouves le bon nombre entre 1 et 10 :", 
                min_value=1, 
                max_value=10, 
                key="mon_essai", 
                on_change=verifier)

# 4. Affichage du résultat
if st.session_state.message:
    if "BRAVO" in st.session_state.message:
        st.success(st.session_state.message)
    else:
        st.info(st.session_state.message)