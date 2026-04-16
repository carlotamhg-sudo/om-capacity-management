import streamlit as st
import google.generativeai as genai
import random

# --- 1. SETUP & THEMES ---
st.set_page_config(page_title="Cap'n Capacity", page_icon="⚓")

# Grandma-friendly CSS
st.markdown("""
    <style>
    .grandma-text { font-size: 24px !important; font-weight: bold; color: #2E4053; }
    .capn-box { background-color: #D6EAF8; padding: 20px; border-radius: 15px; border: 2px solid #3498DB; }
    </style>
    """, unsafe_allow_html=True)  # <-- Change this part right here!

# --- 2. THE CHARACTER (CAP'N CAPACITY) ---
def capn_explains(topic):
    if topic == "Intro":
        st.markdown('<div class="capn-box">', unsafe_allow_index=True)
        st.write("⚓ **Cap'n Capacity says:** 'Ahoy! Capacity is just how much stuff a place can hold or make!'")
        st.write("'Think of a cookie jar. If it fits 100 cookies, that's its **Design Capacity**!'")
        st.markdown('</div>', unsafe_allow_index=True)
    elif topic == "TOC":
        st.markdown('<div class="capn-box">', unsafe_allow_index=True)
        st.write("⚓ **Cap'n Capacity says:** 'A bottleneck is like a skinny neck on a bottle of soda. It doesn't matter how big the bottle is, the soda only comes out as fast as that skinny neck lets it!'")
        st.markdown('</div>', unsafe_allow_index=True)

# --- 3. THE KNOWLEDGE (CITING YOUR CLASS CONTENT) ---
def show_theory():
    st.header("The Captain's Map (Class Theory)")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Time Horizons")
        st.write("* **Long Term:** Factory size and supply chains[cite: 13, 16].")
        st.write("* **Medium Term:** Workforce size and shifts[cite: 15, 17].")
        st.write("* **Short Term:** Who does what today?[cite: 18, 19].")
    
    with col2:
        st.subheader("The Math")
        st.write("Grandma, use these formulas to win the game!")
        st.latex(r"Utilization = \frac{Actual~Output}{Design~Capacity}") # [cite: 125, 126]
        st.latex(r"Efficiency = \frac{Actual~Output}{Effective~Capacity}") # [cite: 118, 119]

# --- 4. THE GAME (FAMOUS COMPANIES) ---
def capacity_game():
    st.header("🎮 The 'Famous Company' Challenge")
    
    company = random.choice(["Amazon Warehouse", "Coca-Cola Bottling", "Tesla Gigafactory", "Netflix Streaming"])
    
    # Generate random data based on PDF examples
    d_cap = random.randint(1000, 2000) # Design [cite: 108]
    e_cap = int(d_cap * 0.8)           # Effective [cite: 109]
    a_out = random.randint(500, e_cap) # Actual [cite: 111]
    
    st.info(f"**SCENARIO:** {company} is running today!")
    st.write(f"- It was built to handle **{d_cap}** units (Design Capacity)[cite: 108].")
    st.write(f"- But with breaks, it usually handles **{e_cap}** units (Effective Capacity)[cite: 110].")
    st.write(f"- Today, they actually made **{a_out}** units (Actual Output)[cite: 111].")
    
    ans_type = st.radio("What do we need to calculate?", ["Utilization", "Efficiency"])
    user_val = st.number_input("Enter percentage (%)", min_value=0.0, max_value=100.0)
    
    if st.button("Check My Answer"):
        if ans_type == "Utilization":
            correct = (a_out / d_cap) * 100
        else:
            correct = (a_out / e_cap) * 100
            
        if abs(user_val - correct) < 0.5:
            st.success(f"⚓ Cap'n is proud! Correct: {correct:.1f}%")
            st.balloons()
        else:
            st.error(f"⚓ Man Overboard! The correct answer was {correct:.1f}%")

# --- 5. MAIN APP ---
def main():
    # Setup API
    if "GOOGLE_API_KEY" in st.secrets:
        genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
    else:
        st.sidebar.warning("Add your API Key to Streamlit Secrets!")

    st.title("⚓ Cap'n Capacity's Learning Wharf")
    
    menu = st.sidebar.selectbox("Go to:", ["Grandma's Intro", "Class Theory", "Play the Game"])
    
    if menu == "Grandma's Intro":
        capn_explains("Intro")
        st.image("https://img.icons8.com/clouds/200/grandmother.png")
        st.markdown('<p class="grandma-text">"Oh, so capacity is just the maximum rate of output! Thank you, Cap\'n!" [cite: 164]</p>', unsafe_allow_index=True)
        
    elif menu == "Class Theory":
        show_theory()
        capn_explains("TOC")
        
    elif menu == "Play the Game":
        capacity_game()

if __name__ == "__main__":
    main()
