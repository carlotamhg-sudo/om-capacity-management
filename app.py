import streamlit as st
import google.generativeai as genai
import random

# --- 1. SETTING THE VOYAGE ---
st.set_page_config(page_title="Cap'n Capacity's Wharf", page_icon="⚓", layout="wide")

# CSS for a better look
st.markdown("""
    <style>
    .stApp { background-color: #f0f8ff; }
    .capn-bubble {
        background-color: #001f3f;
        color: white;
        padding: 20px;
        border-radius: 20px;
        border-left: 10px solid #ff851b;
        margin-bottom: 20px;
        font-family: 'Trebuchet MS', sans-serif;
    }
    .grandma-says {
        font-style: italic;
        color: #2c3e50;
        font-size: 1.2em;
        border-left: 5px solid #2ecc71;
        padding-left: 15px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. THE CAPTAIN'S LOGIC ---
def capn_says(text):
    st.markdown(f'<div class="capn-bubble"><strong>⚓ Cap\'n Capacity:</strong> "{text}"</div>', unsafe_allow_html=True)

def grandma_says(text):
    st.markdown(f'<div class="grandma-says">👵 <em>"{text}"</em></div>', unsafe_allow_html=True)

# --- 3. CLASS THEORY CONTENT ---
def show_theory():
    capn_says("Listen close, ya landlubber! Running a business is like steering a ship. You gotta know your limits!")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("The Three Horizons")
        st.write("Businesses make decisions at three speeds:")
        st.write("- **Long Term (Strategic):** How big is the ship? (Factory size) [cite: 13, 16]")
        st.write("- **Medium Term:** How many sailors do we need? (Workforce) [cite: 15, 17]")
        st.write("- **Short Term:** Who's scrubbing the deck today? [cite: 18, 19]")
        
    with col2:
        st.subheader("The Golden Rules of TOC")
        st.write("1. **The Bottleneck** is the boss! It dictates the speed[cite: 171, 187].")
        st.write("2. Save an hour at the bottleneck, you save an hour for the whole ship[cite: 201].")
        st.write("3. Don't let the fast machines overwork—they'll just create a mess! [cite: 219]")

# --- 4. THE GAME COMPASS ---
def run_game():
    st.header("🎮 The Merchant King Challenge")
    
    biz = random.choice([
        {"name": "Amazon Prime Hub", "unit": "Packages"},
        {"name": "Coca-Cola Bottler", "unit": "Bottles"},
        {"name": "Tesla Battery Line", "unit": "Cells"},
        {"name": "Starbucks Roastery", "unit": "Lattes"}
    ])
    
    # Numbers based on slide examples (like the 1,100 vs 1,000 vs 950 case) [cite: 151]
    design = random.randint(1000, 1500)
    effective = int(design * 0.9)
    actual = random.randint(600, effective)
    
    st.subheader(f"Scenario: {biz['name']}")
    st.write(f"In a perfect world with no storms, you can do **{design} {biz['unit']}** (Design Capacity)[cite: 108].")
    st.write(f"After lunch breaks and maintenance, you plan for **{effective} {biz['unit']}** (Effective Capacity)[cite: 110].")
    st.info(f"Today, the crew actually finished **{actual} {biz['unit']}** (Actual Output)[cite: 111].")
    
    col1, col2 = st.columns(2)
    with col1:
        user_util = st.number_input("What is the Utilization (%)?", min_value=0.0, step=0.1)
    with col2:
        user_eff = st.number_input("What is the Efficiency (%)?", min_value=0.0, step=0.1)
        
    if st.button("Check the Manifest!"):
        # Utilization = Actual / Design [cite: 126]
        # Efficiency = Actual / Effective [cite: 119]
        real_util = round((actual / design) * 100, 1)
        real_eff = round((actual / effective) * 100, 1)
        
        if abs(user_util - real_util) < 0.5 and abs(user_eff - real_eff) < 0.5:
            st.balloons()
            capn_says("By the beard of Neptune! You've got it! You're a Master of Operations!")
        else:
            st.error(f"Arg! We're off course! Correct Util: {real_util}% | Correct Eff: {real_eff}%")
            st.info("Remember: Utilization compares to the *Perfect* world; Efficiency compares to the *Real* plan!")

# --- 5. MAIN APP HUB ---
def main():
    if "GOOGLE_API_KEY" in st.secrets:
        genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
    
    st.title("⚓ Cap'n Capacity's Wharf")
    
    choice = st.sidebar.radio("Navigate to:", ["Grandma's Introduction", "The Captain's Theory", "Play the Game"])
    
    if choice == "Grandma's Introduction":
        capn_says("Ahoy, Madam! I'm the Salty Sage of Supply Chains. I turn messy factories into smooth-sailing gold mines!")
        grandma_says("Oh my, a talking Captain! Tell me, what's a 'Bottleneck'?")
        capn_says("It's the narrow neck of the bottle that stops the rum from pouring fast! In a shop, it's the slowest machine that keeps us from getting rich[cite: 171].")
        
    elif choice == "The Captain's Theory":
        show_theory()
        
    elif choice == "Play the Game":
        run_game()

if __name__ == "__main__":
    main()
