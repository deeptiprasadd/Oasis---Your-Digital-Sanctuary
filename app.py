import streamlit as st
import database as db
from datetime import datetime, timedelta
import pandas as pd
import time
import random

# 1. CONFIG & CSS
# Setting up the page title and icon, and injecting custom CSS to override 
# Streamlit's default flat look. This gives the containers a card-like appearance
# with soft shadows and rounded corners, similar to modern productivity apps.
st.set_page_config(page_title="Oasis", page_icon="🥥", layout="wide")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600&display=swap');
    
    .stApp {
        background-color: #FAFAFA;
        font-family: 'Outfit', sans-serif;
        color: #4A4A4A;
    }
    
    /* Card Style */
    [data-testid="stVerticalBlock"] > [style*="flex-direction: column;"] > [data-testid="stVerticalBlock"] {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 20px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.03);
        border: 1px solid #F0F0F0;
    }
    
    .stCheckbox { padding-top: 15px; }
    
    h1 { color: #2C3E50; letter-spacing: -1px; }
    h2, h3 { color: #5D6D7E; font-weight: 500; }
    
    .stButton>button {
        background: linear-gradient(90deg, #FF9A9E 0%, #FECFEF 99%);
        color: white;
        border: none;
        border-radius: 12px;
        font-weight: bold;
        padding: 0.5rem 1rem;
    }
    
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize the SQLite database connection and ensure tables exist
db.init_db()

# --- HELPERS ---

def get_current_time():
    # This function fixes the timezone issue when deploying to cloud servers.
    # Servers usually run on UTC time, so we manually add 5 hours and 30 minutes 
    # to convert it to Indian Standard Time.
    return datetime.utcnow() + timedelta(hours=5, minutes=30)

def get_greeting_data():
    # Check the current hour to return a time-appropriate greeting and 
    # a corresponding banner image URL for the dashboard header.
    # We use our custom time function here to ensure the greeting matches local IST.
    hour = get_current_time().hour
    if 5 <= hour < 12:
        return "Good Morning ☀️", "https://images.unsplash.com/photo-1506744038136-46273834b3fb?w=1600&q=80"
    elif 12 <= hour < 17:
        return "Good Afternoon 🌤️", "https://images.unsplash.com/photo-1536599018102-9f803c140fc1?w=1600&q=80"
    else:
        return "Good Evening 🌙", "https://images.unsplash.com/photo-1472552944129-b035e9ea3744?w=1600&q=80"

def get_fun_fact():
    # Simple randomizer to pick a fun fact for the dashboard header
    facts = [
        "🐧 Penguins propose to their lifemates with a pebble.",
        "🍌 Bananas are berries, but strawberries aren't.",
        "🐝 Honey never spoils. You could eat 3000-year-old honey.",
        "🐙 Octopuses have three hearts."
    ]
    return random.choice(facts)

# --- SIDEBAR ---
with st.sidebar:
    st.title("🥥 Oasis")
    st.caption("Your digital sanctuary.")
    selected = st.radio("Navigation", ["Dashboard", "Zen Zone", "Library"], index=0)
    st.divider()
    
    # --- HABIT MANAGER ---
    # This section handles the dynamic creation and deletion of habits.
    # It updates the 'habit_types' table in the database.
    with st.expander("✨ Manage Habits"):
        new_habit = st.text_input("Add new habit (e.g. 🎸 Guitar)")
        if st.button("Add Habit"):
            if new_habit:
                db.add_new_habit_type(new_habit)
                st.success(f"Added {new_habit}!")
                st.rerun()
        
        st.write("---")
        st.caption("Your Habits:")
        current_habits = db.get_habit_list()
        for h in current_habits:
            c1, c2 = st.columns([4, 1])
            c1.write(f"• {h}")
            if c2.button("x", key=f"del_{h}"):
                db.delete_habit_type(h)
                st.rerun()

    st.divider()
    # A quick capture form to add tasks directly to the Inbox without leaving the current view
    with st.popover("⚡ Quick Task"):
        t_name = st.text_input("What needs doing?")
        if st.button("Add Task"):
            # We use get_current_time() to ensure the task date is recorded in IST
            db.add_task(t_name, "Inbox", "To Do", get_current_time(), "Medium")
            st.success("Added!")
            st.rerun()

# --- PAGES ---

if selected == "Dashboard":
    greeting, img_url = get_greeting_data()
    
    # Banner Header
    # We are using raw HTML here instead of st.image because we want to overlay 
    # text directly on top of the image with specific styling (gradients, shadows) 
    # which isn't possible with standard Streamlit components.
    st.markdown(f"""
    <div style="
        background-image: linear-gradient(rgba(0, 0, 0, 0.4), rgba(0, 0, 0, 0.4)), url('{img_url}');
        background-size: cover;
        background-position: center;
        border-radius: 20px;
        padding: 40px;
        color: white;
        text-align: left;
        margin-bottom: 20px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    ">
        <h1 style="color: white; margin: 0; font-size: 3em; text-shadow: 2px 2px 4px rgba(0,0,0,0.5);">{greeting}</h1>
        <p style="font-size: 1.2em; margin-top: 10px; opacity: 0.9;">It's <b>{get_current_time().strftime('%A, %d %B')}</b> • {get_fun_fact()}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Widgets
    c1, c2, c3 = st.columns(3)
    with c1:
        with st.container():
            st.markdown("##### 🕰️ Time")
            # Display the clock in IST
            st.title(get_current_time().strftime("%I:%M"))
    with c2:
        with st.container():
            st.markdown("##### 💧 Hydration")
            water = st.number_input("Cups (250ml)", 0, 12, 4)
            st.progress(min(water/8, 1.0))
    with c3:
        with st.container():
            st.markdown("##### 🎯 Focus")
            tasks = db.get_tasks()
            count = len(tasks[tasks['status'] == 'To Do']) if not tasks.empty else 0
            st.metric("Pending Tasks", count)

    st.write("")

    # Main Content
    col_habits, col_tasks = st.columns([1, 2])
    
    with col_habits:
        st.subheader("🌱 Habits")
        
        # --- FIXED HABIT LOGIC (Single Checkbox) ---
        # We fetch the list of habits and their status for the selected date.
        # We default the date picker to the current IST date.
        habits = db.get_habit_list()
        date_sel = st.date_input("Date", get_current_time(), label_visibility="collapsed")
        daily = db.get_daily_habits(date_sel)
        
        with st.container():
            if not habits:
                st.info("No habits added yet. Check the Sidebar!")
            
            for h in habits:
                # 1. Get current status from DB
                is_done = bool(daily.get(h, 0))
                
                # 2. Show ONE checkbox per habit
                new_state = st.checkbox(h, value=is_done, key=h)
                
                # 3. If the user clicks the box, the state changes. 
                # We catch this change, update the database immediately, and rerun the app to reflect the new state.
                if new_state != is_done:
                    db.add_habit_log(h, new_state, date_sel)
                    st.rerun()

    with col_tasks:
        c_a, c_b = st.columns([3,1])
        with c_a: st.subheader("📝 Agenda")
        with c_b: 
            if st.button("🎉 Done"):
                st.balloons()
        
        if not tasks.empty:
            # Sort tasks so pending ones are at the top and completed ones are at the bottom
            tasks = tasks.sort_values(by=['status'], ascending=False)
            for index, row in tasks.iterrows():
                with st.container():
                    t1, t2 = st.columns([5, 1])
                    with t1:
                        # Apply strikethrough styling if the task is marked as done
                        if row['status'] == 'Done':
                             st.markdown(f"<s style='color: #A0A0A0;'>{row['task']}</s>", unsafe_allow_html=True)
                        else:
                             st.markdown(f"**{row['task']}**")
                        st.caption(f"{row['priority']} • {row['category']}")
                    with t2:
                        # Logic to handle task completion.
                        # We use two conditional checkboxes to handle the state transitions (To Do <-> Done)
                        # and update the database instantly.
                        is_done = row['status'] == 'Done'
                        if st.checkbox("", value=is_done, key=f"task_{row['id']}"):
                             if not is_done:
                                db.update_task_status(row['id'], "Done")
                                st.rerun()
                        elif not st.checkbox("", value=is_done, key=f"task_{row['id']}_inv") and is_done:
                                db.update_task_status(row['id'], "To Do")
                                st.rerun()
        else:
            with st.container():
                 st.info("No tasks! Enjoy your day. ☕")

elif selected == "Zen Zone":
    st.title("🧘 Zen Zone")
    st.caption("Disconnect to reconnect.")
    
    with st.container():
        # --- MODIFIED IMAGE SECTION ---
        # Using HTML/CSS to inject the image allows us to chop the sharp corners (border-radius)
        # and control the width percentage, which looks better than the default Streamlit image element.
        st.markdown("""
            <div style="display: flex; justify-content: center; margin-bottom: 20px;">
                <img src="https://neuro.wharton.upenn.edu/wp-content/uploads/2020/04/iStock-Blog2-e1585773724832.jpg"
                     style="
                         width: 60%; /* Adjust this percentage to make it bigger/smaller */
                         max-width: 500px; /* Ensures it doesn't get huge on big screens */
                         height: auto;
                         border-radius: 20px; /* This chops the sharp corners */
                         box-shadow: 0 4px 12px rgba(0,0,0,0.1); /* Optional: adds a nice soft shadow */
                     ">
            </div>
        """, unsafe_allow_html=True)
        # ------------------------------

        t_col1, t_col2 = st.columns(2)
        with t_col1: minutes = st.slider("Focus Duration (min)", 5, 60, 25)
        with t_col2:
            st.write("##")
            if st.button("▶️ Start Focus Session"):
                with st.status("Focusing...", expanded=True):
                    st.write("🌿 Breathe in...")
                    time.sleep(1)
                    st.write("🌬️ Breathe out...")
                    time.sleep(1)
                    st.write("You got this.")
                st.balloons()

elif selected == "Library":
    st.title("📚 Library")
    with st.expander("➕ Add Book"):
        with st.form("book_form"):
            b_title = st.text_input("Title")
            b_url = st.text_input("Cover URL (Optional)")
            submitted = st.form_submit_button("Save")
            if submitted:
                final_img = b_url if b_url else "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=600&q=80"
                # Record the book entry time in IST
                db.add_media_log(b_title, "Book", 5, "", get_current_time(), final_img)
                st.rerun()
    logs = db.get_media_logs()
    if not logs.empty:
        # Display books in a 4-column grid layout
        cols = st.columns(4)
        for idx, row in logs.iterrows():
            with cols[idx % 4]:
                with st.container():
                    # Fallback to a default image if none is provided
                    img_src = row['image_url'] if row['image_url'] else "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=600"
                    # Custom HTML for consistent book cover sizing
                    st.markdown(f'<img src="{img_src}" style="width:100%; height:200px; object-fit:cover; border-radius:10px; margin-bottom:10px;">', unsafe_allow_html=True)
                    st.write(f"**{row['title']}**")
                    st.caption("⭐⭐⭐⭐⭐")
