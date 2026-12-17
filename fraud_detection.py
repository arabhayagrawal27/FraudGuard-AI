
import streamlit as st
import pandas as pd
import joblib
import math
import streamlit.components.v1 as components

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------
st.set_page_config(
    page_title="FraudGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# ---------------------------------
# CUSTOM STYLING
# ---------------------------------
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #e5e7eb;
}

.block-container {
    padding-top: 2rem;
    max-width: 1250px;
}

[data-testid="stMetric"] {
    background: #151f32;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #26344c;
}

div.stButton > button {
    width: 100%;
    border-radius: 10px;
    height: 48px;
    font-weight: bold;
}

div[data-testid="stFormSubmitButton"] button {
    background-color: #2563eb;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# LOAD MODEL
# ---------------------------------
@st.cache_resource
def load_model():
    return joblib.load("fraud_detection_pipeline.pkl")

try:
    model = load_model()
except Exception as e:
    st.error(f"Could not load model: {e}")
    st.stop()

# ---------------------------------
# HEADER
# ---------------------------------
st.title("🛡️ FraudGuard AI")
st.caption("Intelligent Transaction Monitoring & Fraud Risk Assessment")

st.markdown("""
Analyze financial transactions using a trained Machine Learning model.
Enter transaction details to evaluate potential fraud risk.
""")

st.divider()

# ---------------------------------
# TRANSACTION INPUT
# ---------------------------------
st.subheader("💳 Transaction Information")

with st.form("transaction_form"):

    col1, col2 = st.columns(2)

    with col1:
        transaction_type = st.selectbox(
            "Transaction Type",
            ["PAYMENT", "TRANSFER", "CASH_OUT", "DEPOSIT"]
        )

        amount = st.number_input(
            "Transaction Amount",
            min_value=0.0,
            value=1000.0,
            step=100.0
        )

        oldbalanceOrg = st.number_input(
            "Sender's Previous Balance",
            min_value=0.0,
            value=10000.0,
            step=100.0
        )

    with col2:
        newbalanceOrig = st.number_input(
            "Sender's New Balance",
            min_value=0.0,
            value=9000.0,
            step=100.0
        )

        oldbalanceDest = st.number_input(
            "Receiver's Previous Balance",
            min_value=0.0,
            value=0.0,
            step=100.0
        )

        newbalanceDest = st.number_input(
            "Receiver's New Balance",
            min_value=0.0,
            value=0.0,
            step=100.0
        )

    submitted = st.form_submit_button(
        "🔍 Analyze Transaction",
        use_container_width=True
    )

# ---------------------------------
# VALIDATION
# ---------------------------------
if submitted:

    values = [
        amount,
        oldbalanceOrg,
        newbalanceOrig,
        oldbalanceDest,
        newbalanceDest
    ]

    errors = []
    warnings = []

    # Check invalid numbers
    if not all(math.isfinite(v) for v in values):
        errors.append("Enter valid finite numerical values.")

    if amount <= 0:
        errors.append("Transaction amount must be greater than zero.")

    if any(v < 0 for v in values):
        errors.append("Negative balances or amounts are not allowed.")

    if any(v > 1e12 for v in values):
        errors.append("Entered value exceeds the supported input limit.")

    # Transaction consistency checks
    sender_change = oldbalanceOrg - newbalanceOrig
    receiver_change = newbalanceDest - oldbalanceDest

    if transaction_type in ["PAYMENT", "TRANSFER", "CASH_OUT"]:

        if amount > oldbalanceOrg:
            warnings.append(
                "Transaction amount exceeds the sender's previous balance."
            )

        if abs(sender_change - amount) > max(1, amount * 0.01):
            warnings.append(
                "Sender balance change does not match the transaction amount."
            )

    if transaction_type in ["TRANSFER", "CASH_OUT"]:

        if abs(receiver_change - amount) > max(1, amount * 0.01):
            warnings.append(
                "Receiver balance change does not match the transaction amount."
            )

    if errors:

        st.error("Please correct the following input errors:")

        for error in errors:
            st.write("❌", error)

    else:

        # ---------------------------------
        # PREPARE INPUT
        # ---------------------------------
        input_data = pd.DataFrame([{
            "type": transaction_type,
            "amount": amount,
            "oldbalanceOrg": oldbalanceOrg,
            "newbalanceOrig": newbalanceOrig,
            "oldbalanceDest": oldbalanceDest,
            "newbalanceDest": newbalanceDest
        }])

        # ---------------------------------
        # MODEL PREDICTION
        # ---------------------------------
        try:

            prediction = model.predict(input_data)[0]

            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(input_data)[0]
                classes = list(model.classes_)

                if 1 not in classes:
                    st.error("Fraud class (1) was not found in the trained model.")
                    st.stop()

                fraud_score = float(probabilities[classes.index(1)]) * 100
                score_note = "Model-estimated fraud probability"

            else:
                fraud_score = 100.0 if prediction == 1 else 0.0
                score_note = "Binary model output, not a probability"

            # ---------------------------------
            # RISK CLASSIFICATION
            # ---------------------------------
            if fraud_score < 25:
                risk_level = "LOW"
                risk_color = "#22c55e"

            elif fraud_score < 50:
                risk_level = "MEDIUM"
                risk_color = "#eab308"

            elif fraud_score < 75:
                risk_level = "HIGH"
                risk_color = "#f97316"

            else:
                risk_level = "CRITICAL"
                risk_color = "#ef4444"

            # ---------------------------------
            # RESULTS
            # ---------------------------------
            st.divider()
            st.header("📊 Transaction Analysis")

            c1, c2, c3 = st.columns(3)

            c1.metric("Fraud Risk Score", f"{fraud_score:.2f}%")
            c2.metric("Risk Category", risk_level)
            c3.metric(
                "Model Decision",
                "Potential Fraud" if prediction == 1 else "Not Flagged"
            )

            # ---------------------------------
            # ANIMATED ODOMETER
            # ---------------------------------
            st.subheader("🎯 Fraud Risk Odometer")

            gauge_html = f"""
            <html>
            <body style="
                background:#0b1120;
                color:white;
                font-family:Arial;
                text-align:center;
                margin:0;
                padding:10px;
            ">

            <div style="position:relative;width:320px;height:190px;margin:auto;">

                <div style="
                    position:absolute;
                    width:300px;
                    height:150px;
                    left:10px;
                    top:10px;
                    border-radius:160px 160px 0 0;
                    background:conic-gradient(
                        from 270deg at 50% 100%,
                        #22c55e 0deg 45deg,
                        #eab308 45deg 90deg,
                        #f97316 90deg 135deg,
                        #ef4444 135deg 180deg,
                        transparent 180deg 360deg
                    );
                "></div>

                <div style="
                    position:absolute;
                    left:35px;
                    top:35px;
                    width:250px;
                    height:125px;
                    background:#0b1120;
                    border-radius:130px 130px 0 0;
                "></div>

                <div id="needle" style="
                    position:absolute;
                    width:4px;
                    height:105px;
                    background:white;
                    left:158px;
                    top:55px;
                    transform-origin:2px 95px;
                    transform:rotate(-90deg);
                    transition:transform 2s cubic-bezier(.2,.8,.2,1);
                    border-radius:5px;
                "></div>

                <div style="
                    position:absolute;
                    left:150px;
                    top:145px;
                    width:18px;
                    height:18px;
                    background:white;
                    border-radius:50%;
                "></div>

                <div style="
                    position:absolute;
                    top:105px;
                    width:100%;
                    font-size:30px;
                    font-weight:bold;
                " id="score">0%</div>

            </div>

            <div style="
                font-size:22px;
                font-weight:bold;
                color:{risk_color};
            ">{risk_level} RISK</div>

            <div style="color:#94a3b8;font-size:12px;margin-top:8px;">
                {score_note}
            </div>

            <script>
                const score = {fraud_score};
                const needle = document.getElementById("needle");
                const scoreElement = document.getElementById("score");

                setTimeout(() => {{
                    needle.style.transform =
                        `rotate(${{-90 + (score * 1.8)}}deg)`;
                }}, 200);

                let start = null;

                function animate(timestamp) {{
                    if (!start) start = timestamp;

                    let progress = Math.min((timestamp-start)/2000, 1);
                    let eased = 1-Math.pow(1-progress, 3);

                    scoreElement.innerText =
                        (score*eased).toFixed(1) + "%";

                    if(progress < 1) requestAnimationFrame(animate);
                }}

                requestAnimationFrame(animate);
            </script>

            </body>
            </html>
            """

            components.html(gauge_html, height=230)

            # ---------------------------------
            # TRANSACTION SUMMARY
            # ---------------------------------
            st.divider()
            st.subheader("📋 Transaction Summary")

            summary1, summary2 = st.columns(2)

            with summary1:
                st.metric("Transaction Type", transaction_type)
                st.metric("Transaction Amount", f"{amount:,.2f}")
                st.metric("Sender Balance Change", f"{sender_change:,.2f}")

            with summary2:
                st.metric("Previous Sender Balance", f"{oldbalanceOrg:,.2f}")
                st.metric("New Sender Balance", f"{newbalanceOrig:,.2f}")
                st.metric("Receiver Balance Change", f"{receiver_change:,.2f}")

            # ---------------------------------
            # TRANSACTION CHECKS
            # ---------------------------------
            st.divider()
            st.subheader("🔎 Transaction Consistency Checks")

            if warnings:
                for warning in warnings:
                    st.warning("⚠️ " + warning)
            else:
                st.success("No issues detected by the basic balance checks.")

            st.caption(
                "These are rule-based checks, not independent ML predictions. "
                "A warning does not prove fraud."
            )

            # ---------------------------------
            # FINAL DECISION
            # ---------------------------------
            st.divider()
            st.subheader("🧠 Model Assessment")

            if prediction == 1:
                st.error(
                    "⚠️ The model has flagged this transaction as potentially fraudulent."
                )
            else:
                st.success(
                    "✅ The model has not flagged this transaction as fraudulent."
                )

            st.caption(
                "This is an automated screening result, not proof of fraud. "
                "A low score does not guarantee that a transaction is safe."
            )

            # ---------------------------------
            # DOWNLOAD REPORT
            # ---------------------------------
            report = input_data.copy()

            report["fraud_prediction"] = int(prediction)
            report["fraud_score_percent"] = round(fraud_score, 2)
            report["risk_category"] = risk_level

            st.download_button(
                "📥 Download Transaction Report",
                data=report.to_csv(index=False),
                file_name="fraud_analysis_report.csv",
                mime="text/csv",
                use_container_width=True
            )

        except Exception as e:
            st.error(f"Prediction failed: {e}")
