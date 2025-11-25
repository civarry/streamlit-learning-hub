# Streamlit Development Best Practices & Comprehensive Guide

## Table of Contents

1. [Core Concepts](#core-concepts)
2. [Performance Optimization](#performance-optimization)
3. [State Management](#state-management)
4. [Caching Strategies](#caching-strategies)
5. [Layout & UI Design](#layout--ui-design)
6. [Data Handling](#data-handling)
7. [Security Best Practices](#security-best-practices)
8. [Testing & Debugging](#testing--debugging)
9. [Deployment](#deployment)
10. [Common Patterns](#common-patterns)
11. [Anti-Patterns to Avoid](#anti-patterns-to-avoid)

---

## Core Concepts

### App Execution Model

Streamlit apps rerun **top-to-bottom** on every user interaction:

```python
import streamlit as st

# This runs on EVERY interaction
st.title("My App")

# This also runs every time
data = load_data()  # ❌ Inefficient without caching

# User clicks button → Entire script reruns
if st.button("Click me"):
    st.write("Button clicked!")
```

**Key Principle:** Design your app with reruns in mind. Use caching and session state to maintain performance and state.

### Page Configuration

**Always** set page config as the **first** Streamlit command:

```python
import streamlit as st

# ✅ MUST be first - before any other st command
st.set_page_config(
    page_title="My App",
    page_icon="🚀",
    layout="wide",  # or "centered"
    initial_sidebar_state="expanded",  # or "collapsed"
    menu_items={
        'Get Help': 'https://docs.streamlit.io',
        'Report a bug': 'https://github.com/myapp/issues',
        'About': '# My App v1.0'
    }
)

st.title("My App")  # Other commands come after
```

---

## Performance Optimization

### 1. Use Caching Effectively

#### `st.cache_data` - For Data Operations

Use for functions that return **serializable** data (DataFrames, lists, dicts, etc.):

```python
import streamlit as st
import pandas as pd

@st.cache_data
def load_data(file_path):
    """Load CSV file - cached for performance"""
    return pd.read_csv(file_path)

@st.cache_data(ttl=3600)  # Cache for 1 hour
def fetch_api_data(url):
    """Fetch data from API - expires after 1 hour"""
    response = requests.get(url)
    return response.json()

@st.cache_data
def transform_data(df):
    """Heavy data transformation - cached"""
    # Expensive operations here
    return processed_df

# Usage
df = load_data("data.csv")  # Only loads once, then cached
```

**When to use `st.cache_data`:**
- ✅ Loading CSV/Excel files
- ✅ API calls
- ✅ Database queries
- ✅ Data transformations
- ✅ Machine learning inference

#### `st.cache_resource` - For Global Resources

Use for **non-serializable** objects that should be shared globally:

```python
import streamlit as st
from transformers import pipeline

@st.cache_resource
def load_model():
    """Load ML model once and share across all users"""
    return pipeline("sentiment-analysis")

@st.cache_resource
def get_database_connection():
    """Create database connection pool"""
    return create_connection_pool()

@st.cache_resource
def init_session():
    """Initialize heavy resources"""
    return SessionManager()

# Usage
model = load_model()  # Loaded once, shared by all users
```

**When to use `st.cache_resource`:**
- ✅ ML models (TensorFlow, PyTorch, scikit-learn)
- ✅ Database connections
- ✅ File handles
- ✅ Thread pools
- ✅ Global configuration objects

#### Cache Best Practices

```python
# ✅ DO: Set TTL for data that changes
@st.cache_data(ttl=600)  # 10 minutes
def get_live_data():
    return fetch_from_api()

# ✅ DO: Show spinner for long operations
@st.cache_data(show_spinner="Loading data...")
def long_operation():
    return expensive_computation()

# ✅ DO: Use parameters for cache keys
@st.cache_data
def filter_data(df, category, min_value):
    return df[df['category'] == category][df['value'] >= min_value]

# ❌ DON'T: Cache functions with side effects
@st.cache_data
def bad_function():
    send_email()  # Side effect!
    return data

# ❌ DON'T: Mutate cached data
@st.cache_data
def get_data():
    return {"key": "value"}

data = get_data()
data["key"] = "modified"  # ❌ BAD - mutating cached object
```

### 2. Use Fragments for Partial Reruns

Fragments (Streamlit 1.37.0+) allow **partial reruns** for better performance:

```python
import streamlit as st
import time

@st.fragment
def live_chart():
    """This fragment reruns independently"""
    st.line_chart(get_latest_data())
    if st.button("Refresh Chart"):
        st.rerun()  # Only reruns this fragment!

@st.fragment(run_every="10s")
def auto_refresh_stats():
    """Auto-refresh every 10 seconds"""
    st.metric("Active Users", get_active_users())

# Main app doesn't rerun when fragment updates
st.title("Dashboard")
live_chart()
auto_refresh_stats()

# This section only runs on full rerun
expensive_computation()
```

**When to use fragments:**
- ✅ Live updating dashboards
- ✅ Real-time charts
- ✅ Interactive forms isolated from main app
- ✅ Auto-refreshing components

### 3. Lazy Loading

```python
import streamlit as st

# ✅ GOOD: Only load when needed
if st.button("Load Large Dataset"):
    large_df = load_huge_dataset()
    st.dataframe(large_df)

# ❌ BAD: Loads on every rerun
large_df = load_huge_dataset()  # Always loads!
if st.button("Show Data"):
    st.dataframe(large_df)
```

---

## State Management

### Session State Basics

Session State persists data across reruns for each user session:

```python
import streamlit as st

# Initialize state
if 'counter' not in st.session_state:
    st.session_state.counter = 0

# Read state
st.write(f"Counter: {st.session_state.counter}")

# Update state
if st.button("Increment"):
    st.session_state.counter += 1
```

### State Patterns

#### Pattern 1: Form with Validation

```python
import streamlit as st

# Initialize
if 'form_data' not in st.session_state:
    st.session_state.form_data = {}

# Collect input
name = st.text_input("Name", value=st.session_state.form_data.get('name', ''))
email = st.text_input("Email", value=st.session_state.form_data.get('email', ''))

if st.button("Submit"):
    if name and email:
        st.session_state.form_data = {'name': name, 'email': email}
        st.success("Form submitted!")
    else:
        st.error("Please fill all fields")
```

#### Pattern 2: Multi-Step Wizard

```python
import streamlit as st

# Initialize wizard state
if 'step' not in st.session_state:
    st.session_state.step = 1

def next_step():
    st.session_state.step += 1

def prev_step():
    st.session_state.step -= 1

# Step 1
if st.session_state.step == 1:
    st.header("Step 1: Basic Info")
    name = st.text_input("Name")
    if st.button("Next", on_click=next_step):
        st.session_state.name = name

# Step 2
elif st.session_state.step == 2:
    st.header("Step 2: Details")
    st.write(f"Welcome, {st.session_state.name}")
    age = st.number_input("Age", min_value=0)
    col1, col2 = st.columns(2)
    with col1:
        st.button("Back", on_click=prev_step)
    with col2:
        st.button("Next", on_click=next_step)
```

#### Pattern 3: Callbacks for Cleaner Code

```python
import streamlit as st

def increment_counter():
    st.session_state.counter += 1

def reset_counter():
    st.session_state.counter = 0

# Initialize
if 'counter' not in st.session_state:
    st.session_state.counter = 0

# UI
st.write(f"Count: {st.session_state.counter}")

col1, col2 = st.columns(2)
with col1:
    st.button("Increment", on_click=increment_counter)
with col2:
    st.button("Reset", on_click=reset_counter)
```

#### Pattern 4: Widget Key Binding

```python
import streamlit as st

# Initialize
if 'selected_option' not in st.session_state:
    st.session_state.selected_option = "Option 1"

# Widget with key automatically syncs with session state
option = st.selectbox(
    "Choose option",
    ["Option 1", "Option 2", "Option 3"],
    key='selected_option'  # Automatically updates session_state.selected_option
)

# Programmatically change widget value
if st.button("Reset to Option 1"):
    st.session_state.selected_option = "Option 1"
    st.rerun()
```

### State Best Practices

```python
# ✅ DO: Initialize state with defaults
if 'user_data' not in st.session_state:
    st.session_state.user_data = {
        'name': '',
        'preferences': [],
        'settings': {}
    }

# ✅ DO: Use descriptive state keys
st.session_state.user_authentication_token = "abc123"
st.session_state.filtered_dataset_cache = df

# ✅ DO: Clear state when needed
if st.button("Logout"):
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()

# ❌ DON'T: Store non-serializable objects without caution
st.session_state.thread = threading.Thread()  # May cause issues

# ❌ DON'T: Use session state for everything
# Use local variables for temporary calculations
temp_value = x + y  # ✅ Local variable is fine
st.session_state.temp_value = x + y  # ❌ Unnecessary
```

---

## Layout & UI Design

### Responsive Layouts

#### Columns

```python
import streamlit as st

# Equal columns
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Users", "1,234")
with col2:
    st.metric("Revenue", "$45K")
with col3:
    st.metric("Growth", "23%")

# Custom width columns
col1, col2 = st.columns([2, 1])  # 2:1 ratio
with col1:
    st.write("Main content (wider)")
with col2:
    st.write("Sidebar content")

# Gap between columns
col1, col2 = st.columns(2, gap="large")  # or "small", "medium"
```

#### Containers

```python
import streamlit as st

# Container for grouping
with st.container():
    st.header("Section 1")
    st.write("Content here")
    st.button("Action")

# Border container
with st.container(border=True):
    st.write("This has a border")

# Empty container for dynamic updates
placeholder = st.empty()
placeholder.text("Initial text")
# Later...
placeholder.text("Updated text")
```

#### Tabs

```python
import streamlit as st

tab1, tab2, tab3 = st.tabs(["Overview", "Data", "Settings"])

with tab1:
    st.header("Overview")
    st.write("Summary content")

with tab2:
    st.header("Data")
    st.dataframe(df)

with tab3:
    st.header("Settings")
    st.checkbox("Enable feature")
```

#### Expandable Sections

```python
import streamlit as st

with st.expander("Show details"):
    st.write("Hidden content")
    st.dataframe(df)

with st.expander("Advanced options", expanded=True):
    st.slider("Parameter", 0, 100)
```

#### Sidebar

```python
import streamlit as st

# Sidebar content
with st.sidebar:
    st.header("Filters")
    category = st.selectbox("Category", ["A", "B", "C"])
    date_range = st.date_input("Date range")

    st.divider()

    st.header("Settings")
    show_raw = st.checkbox("Show raw data")

# Alternative syntax
category = st.sidebar.selectbox("Category", ["A", "B", "C"])
```

### Spacing & Organization

```python
import streamlit as st

# Dividers
st.write("Section 1")
st.divider()
st.write("Section 2")

# Vertical spacing (Streamlit 1.30+)
st.space(2)  # 2 units of vertical space

# Horizontal spacing in columns
col1, col2 = st.columns([1, 1], gap="large")
```

### Modern UI Components

```python
import streamlit as st

# Pills (chip selection)
option = st.pills("Choose", ["Python", "JavaScript", "Go"], default="Python")

# Segmented control
view = st.segmented_control("View", ["Grid", "List", "Card"])

# Toggle
enabled = st.toggle("Enable feature")

# Feedback widget
sentiment = st.feedback("thumbs")  # or "faces", "stars"

# Badges
st.badge("New feature!", type="info")  # or "success", "warning", "error"

# Popover
with st.popover("More options"):
    st.checkbox("Option 1")
    st.checkbox("Option 2")

# Dialog (modal)
@st.dialog("Confirm action")
def confirm_dialog():
    st.write("Are you sure?")
    if st.button("Yes"):
        st.rerun()

if st.button("Delete"):
    confirm_dialog()
```

---

## Data Handling

### DataFrames

```python
import streamlit as st
import pandas as pd

# Interactive dataframe
st.dataframe(
    df,
    use_container_width=True,
    hide_index=True,
    column_config={
        "price": st.column_config.NumberColumn(
            "Price",
            format="$%.2f"
        ),
        "url": st.column_config.LinkColumn("Website"),
        "image": st.column_config.ImageColumn("Preview")
    }
)

# Data editor (editable table)
edited_df = st.data_editor(
    df,
    num_rows="dynamic",  # Allow adding/deleting rows
    disabled=["id"],  # Lock specific columns
    column_config={
        "status": st.column_config.SelectboxColumn(
            "Status",
            options=["Active", "Inactive", "Pending"]
        )
    }
)

# Detect changes
if edited_df is not None:
    changes = edited_df.compare(df)
    if not changes.empty:
        st.write("Changes detected:", changes)
```

### Column Configuration

```python
import streamlit as st

column_config = {
    "name": st.column_config.TextColumn(
        "Full Name",
        max_chars=100,
        required=True
    ),
    "age": st.column_config.NumberColumn(
        "Age",
        min_value=0,
        max_value=120,
        format="%d years"
    ),
    "price": st.column_config.NumberColumn(
        "Price",
        format="$%.2f"
    ),
    "rating": st.column_config.NumberColumn(
        "Rating",
        format="⭐ %.1f"
    ),
    "website": st.column_config.LinkColumn(
        "Website",
        display_text="Visit"
    ),
    "is_active": st.column_config.CheckboxColumn(
        "Active"
    ),
    "category": st.column_config.SelectboxColumn(
        "Category",
        options=["A", "B", "C"]
    ),
    "created_at": st.column_config.DateColumn(
        "Created",
        format="DD/MM/YYYY"
    ),
    "updated_at": st.column_config.DatetimeColumn(
        "Last Updated",
        format="D MMM YYYY, h:mm a"
    ),
    "progress": st.column_config.ProgressColumn(
        "Progress",
        min_value=0,
        max_value=100,
        format="%d%%"
    ),
    "chart": st.column_config.LineChartColumn(
        "Trend"
    ),
    "image": st.column_config.ImageColumn(
        "Preview"
    )
}

st.dataframe(df, column_config=column_config)
```

### Charts

```python
import streamlit as st
import pandas as pd
import plotly.express as px

# Built-in charts
st.line_chart(df, x="date", y=["sales", "revenue"])
st.bar_chart(df, x="category", y="count")
st.area_chart(df)
st.scatter_chart(df, x="age", y="income", color="gender")

# Map
st.map(df, latitude="lat", longitude="lon")

# Plotly (interactive)
fig = px.line(df, x="date", y="value", title="Interactive Chart")
st.plotly_chart(fig, use_container_width=True)

# Altair (declarative)
import altair as alt
chart = alt.Chart(df).mark_bar().encode(
    x='category',
    y='count'
)
st.altair_chart(chart, use_container_width=True)
```

---

## Security Best Practices

### Secrets Management

```toml
# .streamlit/secrets.toml (DO NOT commit to git!)
[database]
host = "localhost"
port = 5432
username = "admin"
password = "secret123"

api_key = "your-api-key"
```

```python
# app.py
import streamlit as st

# Access secrets
db_host = st.secrets["database"]["host"]
api_key = st.secrets["api_key"]

# Database connection
conn = st.connection(
    "my_database",
    type="sql",
    url=f"postgresql://{st.secrets['database']['username']}:{st.secrets['database']['password']}@{st.secrets['database']['host']}"
)
```

### Input Validation

```python
import streamlit as st
import re

# Email validation
email = st.text_input("Email")
if email:
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        st.error("Invalid email format")

# Number range validation
age = st.number_input("Age", min_value=0, max_value=120)

# File type validation
uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
if uploaded_file:
    if not uploaded_file.name.endswith('.csv'):
        st.error("Only CSV files allowed")

# SQL injection prevention
# ✅ DO: Use parameterized queries
query = "SELECT * FROM users WHERE id = %s"
cursor.execute(query, (user_id,))

# ❌ DON'T: Use string concatenation
query = f"SELECT * FROM users WHERE id = {user_id}"  # Vulnerable!
```

### Authentication Example

```python
import streamlit as st

# Simple authentication (Streamlit 1.32+)
if not st.session_state.get('authenticated', False):
    st.login()
else:
    st.write(f"Welcome, {st.user.email}")
    if st.button("Logout"):
        st.logout()
```

---

## Testing & Debugging

### App Testing

```python
# test_app.py
from streamlit.testing.v1 import AppTest

def test_app():
    """Test app behavior"""
    at = AppTest.from_file("app.py")
    at.run()

    # Check initial state
    assert not at.exception
    assert at.title[0].value == "My App"

    # Simulate button click
    at.button[0].click().run()

    # Check results
    assert at.success[0].value == "Success!"

def test_widget_interaction():
    """Test widget interaction"""
    at = AppTest.from_file("app.py")
    at.run()

    # Set slider value
    at.slider[0].set_value(50).run()

    # Check output
    assert at.text[0].value == "Value: 50"
```

### Debugging Tips

```python
import streamlit as st

# Show debug info
if st.checkbox("Show debug info"):
    st.write("Session state:", st.session_state)
    st.write("Query params:", st.query_params)

# Exception handling
try:
    result = risky_operation()
    st.success("Operation successful")
except Exception as e:
    st.exception(e)  # Shows full traceback

# Performance timing
import time
start = time.time()
expensive_operation()
st.write(f"Took {time.time() - start:.2f} seconds")
```

---

## Deployment

### Configuration Files

```toml
# .streamlit/config.toml
[theme]
primaryColor = "#FF4B4B"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#31333F"
font = "sans serif"

[server]
maxUploadSize = 200
enableCORS = false
enableXsrfProtection = true

[browser]
gatherUsageStats = false

[runner]
magicEnabled = true
fastReruns = true
```

### Requirements

```text
# requirements.txt
streamlit>=1.37.0
pandas>=2.0.0
plotly>=5.0.0
requests>=2.31.0
```

### Deployment Checklist

- [ ] Remove debug code
- [ ] Set `gatherUsageStats = false` in config
- [ ] Add `.streamlit/secrets.toml` to `.gitignore`
- [ ] Test with `streamlit run app.py`
- [ ] Check mobile responsiveness
- [ ] Test both light and dark themes
- [ ] Verify all secrets are in secrets.toml (not hardcoded)
- [ ] Add error handling
- [ ] Optimize with caching
- [ ] Test with slow network

---

## Common Patterns

### Pattern: File Upload & Processing

```python
import streamlit as st
import pandas as pd

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    @st.cache_data
    def load_file(file):
        return pd.read_csv(file)

    df = load_file(uploaded_file)
    st.success(f"Loaded {len(df)} rows")
    st.dataframe(df)

    # Download processed data
    csv = df.to_csv(index=False)
    st.download_button(
        "Download processed data",
        csv,
        "processed.csv",
        "text/csv"
    )
```

### Pattern: Real-time Dashboard

```python
import streamlit as st
import time

st.title("Real-time Dashboard")

@st.fragment(run_every="5s")
def live_metrics():
    st.metric("Active Users", get_active_users())
    st.metric("Requests/min", get_request_rate())

@st.fragment(run_every="10s")
def live_chart():
    st.line_chart(get_latest_data())

live_metrics()
live_chart()
```

### Pattern: Multi-page App

```
my_app/
├── app.py
├── pages/
│   ├── 1_📊_Dashboard.py
│   ├── 2_⚙️_Settings.py
│   └── 3_📈_Analytics.py
└── .streamlit/
    └── config.toml
```

```python
# app.py
import streamlit as st

st.title("Home Page")
st.page_link("pages/1_📊_Dashboard.py", label="Go to Dashboard")

# pages/1_📊_Dashboard.py
import streamlit as st

st.title("Dashboard")
# Dashboard content
```

---

## Anti-Patterns to Avoid

### ❌ Don't: Perform expensive operations without caching

```python
# ❌ BAD
def app():
    df = pd.read_csv("large_file.csv")  # Loads on every rerun!
    model = load_ml_model()  # Loads on every rerun!

# ✅ GOOD
@st.cache_data
def load_data():
    return pd.read_csv("large_file.csv")

@st.cache_resource
def load_model():
    return load_ml_model()
```

### ❌ Don't: Use global variables for state

```python
# ❌ BAD
counter = 0  # Resets on every rerun!

if st.button("Increment"):
    counter += 1  # Never persists

# ✅ GOOD
if 'counter' not in st.session_state:
    st.session_state.counter = 0

if st.button("Increment"):
    st.session_state.counter += 1
```

### ❌ Don't: Nest buttons or forms

```python
# ❌ BAD
if st.button("Outer"):
    if st.button("Inner"):  # Will cause errors!
        pass

# ✅ GOOD - Use session state
if 'show_inner' not in st.session_state:
    st.session_state.show_inner = False

if st.button("Outer"):
    st.session_state.show_inner = True

if st.session_state.show_inner:
    if st.button("Inner"):
        pass
```

### ❌ Don't: Ignore error handling

```python
# ❌ BAD
df = pd.read_csv(uploaded_file)  # Crashes on invalid file

# ✅ GOOD
try:
    df = pd.read_csv(uploaded_file)
    st.success("File loaded successfully")
except Exception as e:
    st.error(f"Error loading file: {e}")
```

---

## Quick Reference Cheat Sheet

### Must-Know Commands

```python
# Page setup (MUST be first)
st.set_page_config(page_title="App", page_icon="🚀", layout="wide")

# Display
st.write("Text or data")
st.title("Title")
st.header("Header")
st.markdown("**Bold** text")

# Data
st.dataframe(df)
st.data_editor(df)
st.metric("Label", value, delta)

# Input
button = st.button("Click")
text = st.text_input("Name")
number = st.number_input("Age")
select = st.selectbox("Choose", options)
file = st.file_uploader("Upload")

# Layout
col1, col2 = st.columns(2)
with st.sidebar:
    pass
with st.expander("Details"):
    pass

# State & Caching
st.session_state.key = value
@st.cache_data
@st.cache_resource

# Charts
st.line_chart(df)
st.bar_chart(df)
st.plotly_chart(fig)

# Status
st.success("Success!")
st.error("Error!")
st.warning("Warning")
st.info("Info")
st.spinner("Loading...")
```

---

## Summary

**Golden Rules:**
1. Always use caching for expensive operations
2. Use session state to persist data across reruns
3. Set page config first
4. Validate user inputs
5. Handle errors gracefully
6. Test in both light and dark themes
7. Use fragments for better performance
8. Never commit secrets to git

This guide covers Streamlit best practices as of version 1.37.0+. Always refer to the official documentation at https://docs.streamlit.io for the latest updates.
