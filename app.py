
import streamlit as st
import pandas as pd
import joblib

# Configuration de la page
st.set_page_config(
    page_title="ChurnGuard AI",
    page_icon="📊",
    layout="wide"
)

# Charger le modèle sauvegardé
model = joblib.load("models/churn_pipeline.joblib")

# Titre
st.title("📊 ChurnGuard AI")
st.subheader("Customer Churn Prediction")
st.write(
    "Analysez le profil d'un client et estimez "
    "son risque de résiliation."
)

st.divider()

# Formulaire client
st.header("Informations du client")

col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox("Genre", ["Female", "Male"])
    senior = st.selectbox("Senior Citizen", [0, 1])
    partner = st.selectbox("Partenaire", ["Yes", "No"])
    dependents = st.selectbox("Personnes à charge", ["Yes", "No"])
    tenure = st.slider("Ancienneté (mois)", 0, 72, 12)
    phone = st.selectbox("Service téléphonique", ["Yes", "No"])
    multiple = st.selectbox(
        "Lignes multiples", ["No", "Yes", "No phone service"]
    )
    internet = st.selectbox(
        "Service Internet", ["DSL", "Fiber optic", "No"]
    )
    security = st.selectbox(
        "Sécurité en ligne", ["Yes", "No", "No internet service"]
    )
    backup = st.selectbox(
        "Sauvegarde en ligne", ["Yes", "No", "No internet service"]
    )

with col2:
    protection = st.selectbox(
        "Protection des appareils",
        ["Yes", "No", "No internet service"]
    )
    support = st.selectbox(
        "Support technique", ["Yes", "No", "No internet service"]
    )
    tv = st.selectbox(
        "Streaming TV", ["Yes", "No", "No internet service"]
    )
    movies = st.selectbox(
        "Streaming Movies", ["Yes", "No", "No internet service"]
    )
    contract = st.selectbox(
        "Type de contrat",
        ["Month-to-month", "One year", "Two year"]
    )
    paperless = st.selectbox("Facturation électronique", ["Yes", "No"])
    payment = st.selectbox(
        "Mode de paiement",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )
    monthly = st.number_input(
        "Facture mensuelle ($)", min_value=0.0, value=70.0
    )
    total = st.number_input(
        "Montant total facturé ($)", min_value=0.0, value=840.0
    )

# Prédiction
if st.button("🔍 Prédire le risque de résiliation"):
    customer = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": protection,
        "TechSupport": support,
        "StreamingTV": tv,
        "StreamingMovies": movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }])

    prediction = model.predict(customer)[0]
    probabilities = model.predict_proba(customer)[0]
    churn_probability = probabilities[
        list(model.classes_).index("Yes")
    ]

    st.divider()
    st.header("Résultat de l'analyse")

    st.metric(
        "Probabilité estimée de résiliation",
        f"{churn_probability * 100:.1f}%"
    )

    if prediction == "Yes":
        st.error("⚠️ Risque de résiliation détecté")
        st.write(
            "Ce client pourrait résilier son abonnement. "
            "Une action de fidélisation peut être envisagée."
        )
    else:
        st.success("✅ Client probablement fidèle")
        st.write(
            "Le modèle ne détecte pas actuellement "
            "de risque élevé de résiliation."
        )
