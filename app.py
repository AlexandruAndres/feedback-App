import streamlit as st


st.set_page_config(page_title="Feedback studenti")

st.title("Feedback studenti")
st.write("Completeaza formularul pentru a trimite feedback despre un curs.")

# Formularul grupeaza toate campurile si trimite datele la apasarea butonului.
with st.form("formular_feedback"):
    nume = st.text_input("Numele tau")

    curs = st.selectbox(
        "Alege cursul",
        ["Python pentru incepatori", "Programare web", "Baze de date", "Algoritmi"],
    )

    evaluare = st.slider("Evaluare (1 = slab, 5 = excelent)", 1, 5, 3)
    comentariu = st.text_area("Comentariu")

    trimite = st.form_submit_button("Trimite feedbackul")

if trimite:
    if nume.strip() == "":
        st.warning("Te rugam sa completezi numele.")
    else:
        st.success(f"Multumim, {nume}! Feedbackul tau pentru cursul {curs} a fost trimis.")
        st.write(f"Evaluare: {evaluare}/5")
