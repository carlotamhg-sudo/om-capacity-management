import streamlit as st
import google.generativeai as genai
import random
import requests
from streamlit_lottie import st_lottie

# --- 1. VOYAGE CONFIGURATION ---
st.set_page_config(page_title="Cap'n Capacity's Wharf", page_icon="⚓", layout="wide")

def load_lottieurl(url: str):
    try:
        r = requests.get(url, timeout=5)
        if r.status_code != 200: return None
        return r.json()
    except: return None

# Reliable Lottie Pirate
lottie_captain = load_lottieurl("https://lottie.host/790f1146-5e2a-4384-9541-11910620677a/A1ZJp9pB7o.json")

# --- 2. THE CAPTAIN'S BRAIN (AI CHAT) ---
if "messages" not in st.session_state:
    st.session_state.messages = []

def get_capn_response(prompt):
    if "GOOGLE_API_KEY" not in st.secrets:
        return "Arg! My brain-vault is locked! Add your 'GOOGLE_API_KEY' to Streamlit Secrets, matey!"
    
    try:
        genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        system_instr = (
            "You are Cap'n Capacity, a salty, witty, and expert Operations Manager. "
            "You speak in nautical metaphors but have deep knowledge of Nigel Slack's 'Operations Management'. "
            "Explain concepts like Bottlenecks, Drum-Buffer-Rope, and Utilization with grit and clarity."
        )
        response = model.generate_content(f"{system_instr}\nUser asks: {prompt}")
        return response.text
    except Exception as e:
        return f"Shipwreck! The AI brain hit a reef: {str(e)}"

# --- 3. THEORY WHARF (EXPANDED CONTENT) ---
def show_theory_wharf():
    st.title("⚓ The Captain's Comprehensive Theory Wharf")
    
    tab1, tab2, tab3 = st.tabs(["Capacity Basics", "Measuring Output", "Theory of Constraints"])
    
    with tab1:
        st.header("What is Capacity?")
        st.write("Capacity is the scale of an operation[cite: 22]. It determines if we can satisfy demand and sets our fixed costs[cite: 50].")
        
        st.subheader("Decision Horizons")
        st.markdown("""
        * **Long Term (Strategic):** Factory size, technology, and supply chain choices[cite: 13, 16].
        * **Medium Term:** Workforce size, shifts, and subcontracting[cite: 15, 17].
        * **Short Term:** Daily scheduling and 'Who does what?'[cite: 18, 19].
        """)
        
        st.subheader("Strategic Strategies")
        st.write("- **Capacity Leading:** Building ahead of demand to ensure you never lose a customer to competitors[cite: 36, 39].")
        st.write("- **Capacity Lagging:** Waiting for demand to prove itself before expanding[cite: 37].")
        st.write("- **Smoothing:** Using inventory to fill the gaps during peak demand periods[cite: 43].")

    with tab2:
        st.header("Measuring Performance")
        st.write("We judge capacity by its effect on costs, revenue, working capital, and service levels (Quality, Speed, Dependability, Flexibility) [cite: 80-89].")
        
        st.subheader("Measures for Different Ships [cite: 92]")
        st.table({
            "Operation": ["Hospital", "Theatre", "Airline", "Retail Store"],
            "Input Measure": ["Beds available", "Seats", "Seats available", "Sales floor area"],
            "Output Measure": ["Patients treated", "Customers entertained", "Passengers carried", "Items sold"]
        })

        st.subheader("The Calculation Gauntlet")
        st.write("There's a difference between a perfect world and the real world [cite: 105-111]:")
        st.latex(r"Utilization = \frac{\text{Actual Output}}{\text{Design Capacity}}")
        st.latex(r"Efficiency = \frac{\text{Actual Output}}{\text{Effective Capacity}}")
        st.info("**Design Capacity:** Absolute max (168 hrs/week)[cite: 135]. **Effective Capacity:** Design minus 'Planned Loss' (maintenance, changeovers)[cite: 131, 136].")

    with tab3:
        st.header("Theory of Constraints (TOC)")
        st.write("A system is only as fast as its slowest sailor—the **Bottleneck**[cite: 171, 187].")
        
        st.subheader("The 5 Steps to Freedom [cite: 207-228]")
        st.markdown("""
        1. **Identify:** Find the constraint (the one preventing better performance).
        2. **Exploit:** Ensure the constraint works at 100% (no breaks!).
        3. **Subordinate:** Make all other steps wait on the constraint.
        4. **Elevate:** Purchase more capacity for that specific step.
        5. **Repeat:** Don't let inertia set in; find the new bottleneck!
        """)
        
        st.subheader("Goldratt's Rules")
        st.write("- **Rule 1:** Balance flow, not capacity[cite: 198].")
        st.write("- **Rule 4:** An hour saved at a bottleneck adds an extra hour to the entire production system[cite: 201].")
        st.write("- **Rule 5:** An hour saved at a non-bottleneck adds an hour to its idle time[cite: 202].")

# --- 4. THE COMMANDER'S EXAM (QUIZ) ---
def run_quiz():
    st.title("🎮 The Merchant King's Final Exam")
    
    q1 = st.radio("1. If Coca-Cola builds a factory BEFORE demand rises to ensure they beat Pepsi, they are...", ["Lagging", "Leading", "Smoothing"])
    if q1 == "Leading": st.success("Correct! Leading builds ahead[cite: 36, 39].")

    q2 = st.radio("2. A machine runs 24/7 (168 hrs). Maintenance takes 20 hrs. Changeovers take 20 hrs. What is the Effective Capacity?", ["168 hrs", "128 hrs", "148 hrs"])
    if q2 == "128 hrs": st.success("Aye! 168 - (20+20) = 128[cite: 136].")

    q3 = st.radio("3. Goldratt says an hour saved at a NON-bottleneck is...", ["Pure Profit", "A waste of time", "Added idle time"])
    if q3 == "Added idle time": st.success("Correct! Rule 5: it just adds idle time[cite: 202].")
    
    q4 = st.radio("4. In 'Drum-Buffer-Rope', what acts as the communication line to stop overproduction?", ["The Drum", "The Buffer", "The Rope"])
    if q4 == "The Rope": st.success("Brilliant! The Rope signals the start to stay in line with the Drum[cite: 275].")

# --- 5. MAIN APP HUB ---
def main():
    st.sidebar.title("⚓ Ship's Wheel")
    page = st.sidebar.radio("Navigate to:", ["Captain's Cabin (Chat)", "Theory Wharf", "Commander's Exam"])

    if page == "Captain's Cabin (Chat)":
        col1, col2 = st.columns([1, 2])
        with col1:
            if lottie_captain: st_lottie(lottie_captain, height=300)
            else: st.title("⚓ (Cap'n is Busy)")
        with col2:
            st.title("Talk to the Cap'n")
            st.write("Ask me about bottlenecks, CCRs, or how to calculate efficiency!")

        for msg in st.session_state.messages:
            with st.chat_message(msg["role"]): st.markdown(msg["content"])

        if prompt := st.chat_input("Speak, landlubber..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"): st.markdown(prompt)
            
            resp = get_capn_response(prompt)
            with st.chat_message("assistant"): st.markdown(resp)
            st.session_state.messages.append({"role": "assistant", "content": resp})

    elif page == "Theory Wharf": show_theory_wharf()
    elif page == "Commander's Exam": run_quiz()

if __name__ == "__main__":
    main()
