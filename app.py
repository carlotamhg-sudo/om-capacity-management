import streamlit as st
import google.generativeai as genai
import random
import requests
from streamlit_lottie import st_lottie

# --- 1. CONFIG & ANIMATION ---
st.set_page_config(page_title="Cap'n Capacity's Wharf", page_icon="⚓", layout="wide")

def load_lottieurl(url: str):
    r = requests.get(url)
    if r.status_code != 200: return None
    return r.json()

# A high-quality Pirate/Captain animation
lottie_captain = load_lottieurl("https://assets5.lottiefiles.com/packages/lf20_6w9vunpx.json")

# --- 2. THE BRAIN (GEMINI CHAT) ---
if "messages" not in st.session_state:
    st.session_state.messages = []

def get_capn_response(prompt):
    if "GOOGLE_API_KEY" not in st.secrets:
        return "Arg! My brain is missing! (Add your API Key to Secrets)"
    
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
    model = genai.GenerativeModel('gemini-pro')
    
    # System Instruction for the Persona
    persona_prompt = f"You are Cap'n Capacity, a salty, experienced Operations Manager. Use nautical metaphors. Talk about bottlenecks, Drum-Buffer-Rope, and utilization. Answer this: {prompt}"
    response = model.generate_content(persona_prompt)
    return response.text

# --- 3. THE WHARF (THEORY) ---
def show_theory():
    st.title("⚓ The Captain's Grand Theory")
    
    with st.expander("🌊 Level 1: Capacity Decisions & Timing", expanded=True):
        st.write("Capacity is the maximum rate of output[cite: 164]. But how do we decide it?")
        st.markdown("""
        * **Strategic (Long Term):** Building the whole fleet (Factory size, technology)[cite: 13, 16].
        * **Tactical (Medium Term):** Hiring the crew and setting shifts[cite: 15, 17].
        * **Operational (Short Term):** Daily tasks and 'Who does what?'[cite: 18, 19].
        * **Lead vs. Lag:** Do we build before demand (Lead) or wait until we're overwhelmed (Lag)? .
        """)

    with st.expander("📐 Level 2: The Math of the Sea"):
        st.write("We measure how well we run using three tiers [cite: 105-111]:")
        st.latex(r"Utilization = \frac{Actual~Output}{Design~Capacity} \text{ (The Absolute Max [cite: 126])}")
        st.latex(r"Efficiency = \frac{Actual~Output}{Effective~Capacity} \text{ (The Realistic Goal [cite: 119])}")
        st.info("Design capacity is 168 hours/week[cite: 135]. Effective capacity subtracts 'Planned Loss'[cite: 136].")

    with st.expander("⛓️ Level 3: Theory of Constraints (TOC)"):
        st.write("A system is only as fast as its **Bottleneck**[cite: 171, 176].")
        st.markdown("""
        1. **Identify:** Find the slowest sailor[cite: 208].
        2. **Exploit:** Ensure the bottleneck never takes a break[cite: 211].
        3. **Subordinate:** Don't let the fast machines overwork![cite: 216].
        4. **Elevate:** Buy a bigger machine for that step[cite: 221].
        5. **Repeat:** The bottleneck will move![cite: 225].
        """)
        st.write("**Drum-Buffer-Rope:** The Drum (Bottleneck) sets the beat, the Buffer protects it, and the Rope signals the start of the line .")

# --- 4. THE COMMANDER'S QUIZ ---
def run_quiz():
    st.title("🎮 The Merchant King Quiz")
    
    # Simple state to track score
    if 'score' not in st.session_state: st.session_state.score = 0
    
    questions = [
        {
            "q": "Amazon decides to build a factory BEFORE they have the customers. What is this?",
            "options": ["Capacity Leading", "Capacity Lagging", "Smoothing"],
            "correct": "Capacity Leading",
            "cite": "[cite: 36]"
        },
        {
            "q": "Coca-Cola saves 1 hour on a NON-bottleneck machine. What happens?",
            "options": ["System speed increases", "Idle time increases", "Inventory decreases"],
            "correct": "Idle time increases",
            "cite": ""
        },
        {
            "q": "In 'Drum-Buffer-Rope', what sets the pace of production?",
            "options": ["The Rope", "The Buffer", "The Drum (Constraint)"],
            "correct": "The Drum (Constraint)",
            "cite": "[cite: 274]"
        }
    ]

    for i, q in enumerate(questions):
        st.subheader(f"Question {i+1}")
        choice = st.radio(q['q'], q['options'], key=f"q{i}")
        if st.button(f"Submit Answer {i+1}"):
            if choice == q['correct']:
                st.success(f"Correct! {q['cite']}")
                st.session_state.score += 1
            else:
                st.error(f"Wrong! The correct answer was {q['correct']}. {q['cite']}")

# --- 5. MAIN APP ---
def main():
    st.sidebar.title("⚓ Navigation")
    page = st.sidebar.radio("Go to:", ["The Captain's Cabin (Chat)", "Theory Wharf", "Merchant Quiz"])

    if page == "The Captain's Cabin (Chat)":
        col1, col2 = st.columns([1, 2])
        with col1:
            st_lottie(lottie_captain, height=300)
        with col2:
            st.title("Chat with Cap'n Capacity")
            st.write("Ask me anything about Bottlenecks, TOC, or your Class Slides!")

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if prompt := st.chat_input("Ask the Cap'n..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
            
            response = get_capn_response(prompt)
            with st.chat_message("assistant"):
                st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})

    elif page == "Theory Wharf":
        show_theory()
        
    elif page == "Merchant Quiz":
        run_quiz()

if __name__ == "__main__":
    main()
