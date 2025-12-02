import streamlit as st

# -------------------------------
# Worker Data (Updated)
# -------------------------------
daily_wage_workers_data = {
    "Plumber": [
        {"name": "Mr. Ramesh Kumar", "contact": "9876543210", "experience": "5 years"},
        {"name": "Mr. Suresh Kumar", "contact": "9988776655", "experience": "2 years"},
    ],
    "Electrician": [
        {"name": "Mr. Adil Ahmed", "contact": "8765432109", "experience": "8 years"},
        {"name": "Mr. Babu Lal", "contact": "8888999900", "experience": "4 years"},
    ],
    "Carpenter": [
        {"name": "Mr. Gopal Das", "contact": "7654321098", "experience": "10 years"},
    ],
    "Painter": [
        {"name": "Mr. Salim Ansari", "contact": "9898989898", "experience": "6 years"},
    ],
    "Labour": [
        {"name": "Mr. Birju Lal", "contact": "9090909090", "experience": "3 years"},
    ],
    "Welder": [
        {"name": "Mr. Farhan Sheikh", "contact": "9797979797", "experience": "7 years"},
    ]
}

# -------------------------------
# Streamlit Page Config & UI
# -------------------------------
st.set_page_config(
    page_title="HunarHub Worker Search",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Background + Title styling
st.markdown("""
    <style>
        body {
            background-color: #F5F7FA;
        }

        .title {
            text-align: center;
            font-size: 40px;
            font-weight: 900;
            color: #2C3E50;
        }

        .subtitle {
            text-align: center;
            font-size: 18px;
            color: #34495E;
            margin-bottom: 30px;
        }

        .card {
            padding: 18px;
            border-radius: 12px;
            background: #ffffff;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
            margin-bottom: 12px;
        }

        .searchbox input {
            border-radius: 10px !important;
            border: 2px solid #5DADE2 !important;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<div class='title'> HunarHub Worker Search</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Find skilled workers instantly by typing the skill you need</div>", unsafe_allow_html=True)

# -------------------------------
# Search Input
# -------------------------------
with st.container():
    st.markdown("<div class='searchbox'>", unsafe_allow_html=True)
    skill_input = st.text_input("Search for a skill (e.g., plumber, carpenter, electrician):", "")
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------
# Search Logic
# -------------------------------
if skill_input:
    formatted_skill = skill_input.strip().title()

    if formatted_skill in daily_wage_workers_data:
        workers = daily_wage_workers_data[formatted_skill]

        st.success(f"Found {len(workers)} worker(s) for skill: *{formatted_skill}*")
        st.write("")

        # Display worker cards
        for worker in workers:
            st.markdown(
                f"""
                <div class='card'>
                    <h4 style='color:#2C3E50; margin-bottom:6px;'>{worker['name']}</h4>
                    <p><b>Contact:</b> {worker['contact']}</p>
                    <p><b>Experience:</b> {worker['experience']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.error(f"No workers found for: *{formatted_skill}*")
        st.info("Try searching: Plumber, Electrician, Carpenter, Painter, Labour, Welder")

else:
    st.info("Type a skill above to begin searching…")