import streamlit as st

st.set_page_config(page_title="Career GPS", layout="centered")

# ---------- STYLE ----------
st.markdown("""
<style>
.stButton>button {
    background-color: #007BFF;
    color: white;
    border-radius: 10px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------- SESSION ----------
if "page" not in st.session_state:
    st.session_state.page = "login"

if "coins" not in st.session_state:
    st.session_state.coins = 0

# ---------- LOGIN ----------
if st.session_state.page == "login":

    st.title("🚀 Career GPS")

    name = st.text_input("Enter Name")
    degree = st.text_input("Enter Degree")
    year = st.selectbox("Year", ["1st", "2nd", "3rd", "4th"])

    if st.button("Start"):
        if name.strip() != "" and degree.strip() != "":
            st.session_state.name = name
            st.session_state.page = "questions"
            st.rerun()
        else:
            st.error("Fill all details!")

# ---------- QUESTIONS ----------
elif st.session_state.page == "questions":

    st.title("🧠 Smart Questions")
    st.write(f"Welcome {st.session_state.name} 👋")

    # 👉 Using EMPTY default safely
    q1 = st.selectbox("1. When something stops working?", ["Select","Fix it","Wait","New idea"])
    q2 = st.selectbox("2. What excites you?", ["Select","Tech","Gov exam","Startup"])
    q3 = st.selectbox("3. Free time?", ["Select","Explore","Study","Business"])
    q4 = st.selectbox("4. Rules?", ["Select","Flexible","Strict","Own path"])
    q5 = st.selectbox("5. Success?", ["Select","Build","Secure","Own"])
    q6 = st.selectbox("6. Failure?", ["Select","Retry","Consistent","Risk"])
    q7 = st.selectbox("7. Environment?", ["Select","Dynamic","Stable","Flexible"])
    q8 = st.selectbox("8. Role?", ["Select","Solver","Authority","Leader"])
    q9 = st.selectbox("9. Motivation?", ["Select","Skills","Stability","Freedom"])
    q10 = st.selectbox("10. Shortcut?", ["Select","Smart","Method","Own way"])

    if st.button("Analyze 🚀"):

        answers = [q1,q2,q3,q4,q5,q6,q7,q8,q9,q10]

        # VALIDATION
        if "Select" in answers:
            st.error("Please answer all questions!")
        else:
            score = {"IT":0, "GOV":0, "BUS":0}

            for ans in answers:
                if ans in ["Fix it","Tech","Explore","Flexible","Build","Retry","Dynamic","Solver","Skills","Smart"]:
                    score["IT"] += 1
                elif ans in ["Wait","Gov exam","Study","Strict","Secure","Consistent","Stable","Authority","Stability","Method"]:
                    score["GOV"] += 1
                else:
                    score["BUS"] += 1

            st.session_state.result = max(score, key=score.get)
            st.session_state.page = "result"
            st.rerun()

# ---------- RESULT ----------
elif st.session_state.page == "result":

    st.title("🎯 Your Result")

    result = st.session_state.result

    st.balloons()
    st.success(f"Your Career Path: {result}")

    if result == "IT":
        st.info("💻 Roles: Developer | Data Analyst | Tester")
    elif result == "GOV":
        st.info("🏛️ Roles: TNPSC | Banking | UPSC")
    else:
        st.info("🚀 Roles: Startup | Freelancer | Entrepreneur")

    if st.button("View Roadmap"):
        st.session_state.page = "roadmap"
        st.rerun()

# ---------- ROADMAP ----------
elif st.session_state.page == "roadmap":

    st.title("🚀 Your Roadmap")

    coins = 0

    t1 = st.checkbox("Learn Basics")
    t2 = st.checkbox("Practice Skills")
    t3 = st.checkbox("Build Projects")
    t4 = st.checkbox("Apply for Jobs")

    if t1: coins += 10
    if t2: coins += 10
    if t3: coins += 10
    if t4: coins += 10

    st.success(f"🪙 Coins: {coins}")

    # 🎁 REWARDS
    st.markdown("### 🎁 Rewards")

    if coins >= 40:
        st.success("🏆 Gold Badge Earned!")
    elif coins >= 20:
        st.info("🥈 Silver Badge Earned!")
    elif coins > 0:
        st.warning("🥉 Bronze Badge Earned!")

    # 📊 PROGRESS
    st.progress(coins / 40)

    # 🔔 NOTIFICATIONS
    st.markdown("### 🔔 Notifications")
    st.info("📢 Workshop: AI & ML")
    st.info("💼 Internship: Web Development")
    st.info("📚 Course: NPTEL Python")

    if coins == 40:
        st.balloons()

    if st.button("Restart"):
        st.session_state.page = "login"
        st.rerun()