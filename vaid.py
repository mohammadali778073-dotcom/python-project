
import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="AI in Personalized Medicine", layout="wide")


st.title(" AI Chatbot for Personalized Medicine")
st.write("This chatbot helps answer questions related to healthcare, genetics, treatment personalization, AI in medicine, etc.")

API_KEY = "AIzaSyCo0NZr9xLtffttq8csRhGYbiWFV8wl12Y"
genai.configure(api_key=API_KEY)


model = genai.GenerativeModel("gemini-2.5-flash")

st.sidebar.header("⚙ Settings")
temperature = st.sidebar.slider("AI Creativity Level", 0.0, 1.0, 0.3)

if st.sidebar.button("Clear Conversation"):
    st.session_state.chat = []

if "chat" not in st.session_state:
    st.session_state.chat = []


user_input = st.text_input("💬 Ask anything about personalized medicine:")

if st.button("Send"):
    if user_input.strip() != "":
    
        st.session_state.chat.append(("You", user_input))

        try:
            response = model.generate_content(
                user_input,
                generation_config={"temperature": temperature}
            )
            bot_text = response.text

        except Exception as error:
            bot_text = "⚠ Sorry, something went wrong: " + str(error)

        st.session_state.chat.append(("AI Bot", bot_text))
    else:
        st.warning("Please type a question.")


st.subheader("🧾 Conversation")

for sender, message in st.session_state.chat:
    st.write(f"{sender}:** {message}")


with st.expander("Example Personalized Medicine Questions"):
    st.write("""
    - What is personalized medicine?
    - How can AI help in cancer detection?
    - Explain genetic testing in simple words.
    - How AI improves treatment planning?
    - Difference between traditional and personalized medicine.
    - How can AI predict diseases?
    """)