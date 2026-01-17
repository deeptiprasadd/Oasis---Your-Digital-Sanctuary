# Oasis — Digital Sanctuary 

**Live Demo:** https://oasis--digital-sanctuary.streamlit.app/

A comprehensive personal productivity dashboard designed to bring clarity and calm to your daily chaos. Built with **Streamlit**, **SQLite**, and custom **CSS**, Oasis combines the functionality of a task manager, habit tracker, and media library into a single, aesthetically pleasing interface.

Oasis helps users organise their day, track hydration and focus, enter deep work states, and catalogue their reading journey—all wrapped in a UI that adapts to the time of day.

---

## Features at a Glance

- **Dynamic Time-of-Day Dashboard** — Morning, Afternoon, and Evening themes  
- **Aesthetic Card UI** — Soft shadows and rounded corners using custom CSS  
- **Task Management** — Quick capture, priority sorting, and completion tracking  
- **Customizable Habit Tracker** — Add or delete habits dynamically  
- **Zen Zone** — Distraction-free deep focus with breathing exercises  
- **Media Library** — Visual book cover gallery with auto-sizing  
- **Mood Tracker & Hydration** — Interactive logging widgets  
- **Persistent Database** — SQLite-backed local storage  
- **Gamification** — Confetti celebrations on task completion  

---

## 1. App Overview

The application is divided into three main navigation sections:

- **Dashboard** — Central command center for your day  
- **Zen Zone** — Distraction-free deep work mode  
- **Library** — Visual log for your reading list  
- **Sidebar** — Quick task capture, habit management, and mood checks  

---

## 2. The Dashboard

### Dynamic Header

The application checks system time to render a contextual greeting and background banner image (Sunrise, Golden Hour, or Night). A random **Fun Fact** is displayed on each reload.

### Widgets

Three core metrics are displayed at the top:

1. **Time** — Current system time  
2. **Hydration** — Interactive counter for water intake  
3. **Focus** — Real-time count of pending tasks  

### Agenda & Habits

- **Habits** — Customizable habits with instant persistence to the database  
- **Agenda** — Tasks sorted by status; completed tasks are struck through  
- Clicking **Finish** triggers a balloon animation  

---

## 3. Sidebar Utilities

### Habit Manager  
*Navigate to: Sidebar → Manage Habits*

- Add habits by name (e.g., *Guitar*)  
- Delete habits you no longer want to track  

### Quick Capture  
*Navigate to: Sidebar → Quick Task*

- Rapid task entry without leaving the current view  

### Mood Check

- Visual slider to log mood state (Cloudy → Rainbow)

---

## 4. Zen Zone

### Focus Mode Workflow

1. Open **Zen Zone** from the sidebar  
2. Select duration (5–60 minutes)  
3. Start session  
   - Guided breathing prompts  
   - Celebration animation on completion  

---

## 5. Library Section

### Book Logging

1. Open **Add Book** expander  
2. Enter **Title**  
3. Paste **Cover URL** (optional)  
4. Click **Save**  

### Gallery View

Books are rendered in a responsive 4-column grid using custom HTML injection to ensure consistent sizing and rounded covers.

---

## 6. Workflow Diagram

graph TD
    User[User Interaction] --> App[app.py Frontend]
    
    subgraph Frontend
        App --> CSS[Custom CSS Injection]
        App --> Nav[Sidebar Navigation]
        App --> Page[Page Routing]
    end
    
    App --> DB[database.py Backend]
    
    subgraph Backend
        DB --> Init[init_db Table Creation]
        DB --> CRUD[CRUD Operations]
        DB --> Store[(Oasis.db SQLite)]
    end
    
    DB --> UI[UI Updates]
    UI --> Rerun[st.rerun Refresh]
    UI --> HTML[Dynamic HTML Rendering]

## 7. Function Descriptions

### Database Initialization

**init_db()**  
Initializes the SQLite database `Oasis.db`. Creates the following tables if they do not exist:

- `tasks`
- `habits`
- `habit_types`
- `media`

Default habits are inserted on the first run.

---

### Task Management

**add_task(task, category, status, due_date, priority)**  
Inserts a new task into the database.

**get_tasks()**  
Fetches all tasks as a Pandas DataFrame.

**update_task_status(task_id, new_status)**  
Updates task status when checkboxes are toggled.

---

### Habit Logic

**get_habit_list()**  
Returns all active habit names.

**add_new_habit_type(habit_name)**  
Adds a new custom habit.

**delete_habit_type(habit_name)**  
Removes a habit from tracking.

**add_habit_log(habit_name, status, date)**  
Stores daily habit completion using `INSERT OR REPLACE`.

---

### Media & Utilities

**add_media_log(title, type, rating, ...)**  
Stores book metadata in the library.

**get_greeting_data()**  
Determines greeting text and background image based on system time.

---

## 8. Project Structure

Oasis-App/
│
├── app.py                # Main application entry point & UI logic
├── database.py           # Backend logic & SQLite connection
├── Oasis.db              # Auto-generated local database

## 9. Installation & Deployment

### Local Installation

# Install dependencies
pip install streamlit pandas

# Run the app
streamlit run app.py

## Technologies Used

- **Frontend**: Streamlit (Python)
- **Backend**: SQLite3
- **Data Handling**: Pandas
- **Styling**: Custom HTML/CSS, Google Fonts (Outfit)
- **Assets**: Unsplash Images


