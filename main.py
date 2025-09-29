import streamlit as st

# Quiz Questions
quiz_data = [
    {"question": "What is the capital of France?",
     "options": ["Berlin", "Madrid", "Paris", "Rome"], "answer": "Paris"},
    {"question": "Which planet is known as the Red Planet?",
     "options": ["Earth", "Mars", "Jupiter", "Venus"], "answer": "Mars"},
    {"question": "What is the largest mammal?",
     "options": ["Elephant", "Blue Whale", "Giraffe", "Shark"], "answer": "Blue Whale"},
    {"question": "Who developed Python programming language?",
     "options": ["James Gosling", "Dennis Ritchie", "Guido van Rossum", "Bjarne Stroustrup"], "answer": "Guido van Rossum"},
    {"question": "Which gas do plants absorb from the atmosphere?",
     "options": ["Oxygen", "Carbon Dioxide", "Nitrogen", "Hydrogen"], "answer": "Carbon Dioxide"},
    {"question": "What is the national sport of Japan?",
     "options": ["Sumo Wrestling", "Cricket", "Football", "Tennis"], "answer": "Sumo Wrestling"},
    {"question": "Which is the smallest prime number?",
     "options": ["0", "1", "2", "3"], "answer": "2"},
    {"question": "Which continent is the Sahara Desert located in?",
     "options": ["Asia", "Africa", "Australia", "South America"], "answer": "Africa"},
    {"question": "What is the currency of the USA?",
     "options": ["Euro", "Pound", "Dollar", "Yen"], "answer": "Dollar"},
    {"question": "Which organ purifies our blood?",
     "options": ["Heart", "Kidney", "Liver", "Lungs"], "answer": "Kidney"},
]

# --- Session State ---
if "score" not in st.session_state:
    st.session_state.score = 0
if "q_index" not in st.session_state:
    st.session_state.q_index = 0

st.title("📝 Quiz App with Streamlit")

total = len(quiz_data)

# --- Show Question ---
if st.session_state.q_index < total:
    q = quiz_data[st.session_state.q_index]
    st.subheader(f"Q{st.session_state.q_index + 1}: {q['question']}")

    choice = st.radio("Choose an option:", q["options"], key=f"q_{st.session_state.q_index}")

    if st.button("Submit"):
        if choice == q["answer"]:
            st.success("✅ Correct!")
            st.session_state.score += 1
        else:
            st.error(f"❌ Wrong! Correct: {q['answer']}")
        st.session_state.q_index += 1
        st.rerun()

# --- Show Final Result ---
else:
    percentage = (st.session_state.score / total) * 100

    st.header("🎉 Quiz Completed!")
    st.write(f"✅ Score: **{st.session_state.score} / {total}**")
    st.write(f"📊 Percentage: **{percentage:.2f}%**")   # <-- Always shows here

    if st.button("Restart Quiz"):
        st.session_state.score = 0
        st.session_state.q_index = 0
        st.rerun()
