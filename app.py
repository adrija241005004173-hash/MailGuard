from pathlib import Path
import joblib
import streamlit as st
import time

st.set_page_config(
    page_title="MailGuard | SMS Security",
    page_icon="🛡️",
    layout="centered"
)



@st.cache_resource
def load_model():
    return joblib.load("models/spam_model.pkl")

model = load_model()

# Load CSS file
css = Path("assets/style.css").read_text(encoding="utf-8")

# Apply CSS to Streamlit
st.markdown(
    f"<style>{css}</style>",
    unsafe_allow_html=True
)

# Load HTML


header_html = Path("templates/header.html").read_text(
    encoding="utf-8"
)

# st.markdown(header_html, unsafe_allow_html=True)
st.html(header_html)



# Get user input
# message = st.text_area(
#     "Paste your SMS message",
#     height=150
# )

# if st.button("Analyze Message"):

#     if not message.strip():
#         st.warning("Please enter a message.")

#     else:
#         # Predict using saved Pipeline
#         prediction = model.predict([message])[0]
#         probabilities = model.predict_proba([message])[0]

#         spam_probability = round(probabilities[1] * 100, 2)
#         ham_probability = round(probabilities[0] * 100, 2)

#         # Choose result
#         if prediction == 1:
#             status_class = "spam"
#             status_icon = "⚠️"
#             status_title = "SPAM DETECTED"
#             status_message = "This message appears suspicious."
#         else:
#             status_class = "ham"
#             status_icon = "✓"
#             status_title = "MESSAGE IS HAM"
#             status_message = "This message is classified as non-spam."

#         # Load result template
#         result_html = Path("templates/result.html").read_text(
#             encoding="utf-8"
#         )

#         # Dynamic values
#         replacements = {
#             "__STATUS_CLASS__": status_class,
#             "__STATUS_ICON__": status_icon,
#             "__STATUS_TITLE__": status_title,
#             "__STATUS_MESSAGE__": status_message,
#             "__SPAM_PROBABILITY__": f"{spam_probability:.2f}",
#             "__HAM_PROBABILITY__": f"{ham_probability:.2f}",
#             "__SPAM_WIDTH__": str(spam_probability),
#             "__HAM_WIDTH__": str(ham_probability)
#         }

#         for key, value in replacements.items():
#             result_html = result_html.replace(key, value)

#         # st.markdown(result_html, unsafe_allow_html=True)
#         st.html(result_html)




# =========================================
# MESSAGE ANALYZER
# =========================================

def clear_message():
    st.session_state.message = ""

with st.container(key="analyzer-card"):

    st.markdown("""
        <div class="mg-section-title">
             Message Analyzer
        </div>

        <div class="mg-section-description">
            
        </div>
    """, unsafe_allow_html=True)

    # User message input
    message = st.text_area(
        "Your message",
        placeholder="Paste your SMS message here...",
        height=150,
        key="message",
        label_visibility="collapsed"
    )

    # Character counter
    st.caption(f"✎  {len(message)} characters")

    # Analyze and Clear buttons
    col1, col2 = st.columns([3, 1])

    with col1:
        analyze = st.button(
            "✦  Analyze Message",
            use_container_width=True,
            type="primary"
        )

    with col2:
        st.button(
            "Clear",
            key="clear-button",
            use_container_width=True,
            on_click=clear_message
        )

    # Scanning animation placeholder
    scan_placeholder = st.empty()

    if analyze:

        if not message.strip():
            st.warning("Please enter a message first!")

        else:

            # Show scanning animation
            scan_placeholder.html("""
                <div class="mg-scanning">

                    <div class="mg-scanning-text">
                        <span class="mg-scan-indicator"></span>
                        Analyzing message...
                    </div>

                    <div class="mg-scan-track">
                        <div class="mg-scan-line"></div>
                    </div>

                </div>
            """)

            # Run ML prediction
            prediction = model.predict([message])[0]
            probabilities = model.predict_proba([message])[0]

            spam_probability = round(probabilities[1] * 100, 2)
            ham_probability = round(probabilities[0] * 100, 2)

            # Brief visual pause so the animation is visible
            time.sleep(0.8)

            # Remove scanning animation
            scan_placeholder.empty()

            # Choose result styling
            if prediction == 1:
                status_class = "spam"
                status_icon = "⚠️"
                status_title = "SPAM DETECTED"
                status_message = "This message appears suspicious."

            else:
                status_class = "ham"
                status_icon = "✓"
                status_title = "MESSAGE IS HAM"
                status_message = "This message is classified as non-spam."

            # Load HTML result template
            result_html = Path(
                "templates/result.html"
            ).read_text(encoding="utf-8")

            # Dynamic result values
            replacements = {
                "__STATUS_CLASS__": status_class,
                "__STATUS_ICON__": status_icon,
                "__STATUS_TITLE__": status_title,
                "__STATUS_MESSAGE__": status_message,
                "__SPAM_PROBABILITY__": f"{spam_probability:.2f}",
                "__HAM_PROBABILITY__": f"{ham_probability:.2f}",
                "__SPAM_WIDTH__": str(spam_probability),
                "__HAM_WIDTH__": str(ham_probability)
            }

            for key, value in replacements.items():
                result_html = result_html.replace(key, value)

            # Display result
            st.html(result_html)


# =========================================
# FOOTER
# =========================================

st.html("""
    <div class="mg-footer">
        <strong>🛡️ MailGuard</strong>
        
    </div>
""")
