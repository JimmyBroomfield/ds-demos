import streamlit as st
import time

st.set_page_config(page_title="Toy Store Predictor", layout="centered")

# --- 1. THE STORY ---
st.title("🔮 The Toy Store Crystal Ball")
st.write("### Can you guess how many toys we will sell today?")

# --- 2. THE DATA (CLUES) ---
st.header("🕵️‍♂️ Look at the Clues!")
col1, col2 = st.columns(2)

with col1:
    is_holiday = st.toggle("Is there a Holiday?", value=False)
    holiday_emoji = "🎉" if is_holiday else "📆"
    st.write(f"## {holiday_emoji}")

with col2:
    did_you_eat_veggies = st.toggle("Did the children eat their vegetables?", value=True)
    veggie_emoji = "🥦" if did_you_eat_veggies else "🍪"
    st.write(f"## {veggie_emoji}")

# --- 3. THE FORECAST (THEIR GUESS) ---
st.divider()
st.subheader("How many 🧸 Teddy Bears should we put on the shelf?")
guess = st.select_slider("Slide to guess!", options=list(range(0, 11)))

# --- 4. THE REVEAL ---
if st.button("🚀 CLICK TO SEE THE FUTURE"):
    # Simple Logic (The "Secret Math")
    # Base sales is 3. Sun adds 2. Birthday adds 5.
    real_demand = 3
    if did_you_eat_veggies: real_demand += 2
    if is_holiday: real_demand += 5
    
    # Visual "Processing"
    with st.spinner("Calculating..."):
        time.sleep(1)
    
    st.write(f"## {real_demand} parent wanted to get Bears for their kids!")
    
    # The Comparison (What Data Scientists do!)
    if guess == real_demand:
        st.balloons()
        st.success("🌟 PERFECT! You are a Super Forecaster! Everyone is happy!")
        st.write("🧸" * real_demand)
    elif guess > real_demand:
        leftover = guess - real_demand
        if leftover == 1:
            st.warning(f"Oh no! We have {leftover} bear left over. It is getting lonely!")
        else:
            st.warning(f"Oh no! We have {leftover} bears left over. They are getting lonely!")
        st.write("🧸" * real_demand + "💤" * leftover)
    else:
        missing = real_demand - guess
        if missing == 1:
            st.error(f"Oh no! {missing} kid is crying because the store is empty!")
        else:
            st.error(f"Oh no! {missing} kids are crying because the store is empty!")
        st.write("🧸" * guess + "😢" * missing)

# --- 5. THE LESSON ---
st.info(f"""
**What is Data Science?**
It's using clues (like the weather and holidays) to make a really good guess so that:
1. No bears are left lonely 💤
2. No kids are left crying 😢
""")
