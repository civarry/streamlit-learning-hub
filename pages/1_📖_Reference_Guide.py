import streamlit as st
import pandas as pd
import numpy as np
import time
from datetime import datetime

# ============================================================================
# PAGE CONFIGURATION - MUST BE FIRST
# ============================================================================
st.set_page_config(
    page_title="Streamlit Reference Guide",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# REASON: Page config MUST be the first Streamlit command
# Sets page metadata, layout, and initial UI state
# ============================================================================

# Initialize session state
if 'counter' not in st.session_state:
    st.session_state.counter = 0
if 'sample_data' not in st.session_state:
    st.session_state.sample_data = None

# ============================================================================
# THEME-AWARE CSS
# ============================================================================
# REASON: Using CSS variables ensures components adapt to light/dark theme
# Hard-coded colors break when users switch themes
# ============================================================================

st.markdown("""
<style>
/* Theme-aware card - adapts to light/dark mode */
.reference-card {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 4px solid var(--primary-color);
    border-radius: 8px;
    padding: 20px;
    margin: 15px 0;
}

.reason-box {
    background-color: var(--background-color);
    color: var(--text-color);
    border: 2px solid var(--primary-color);
    border-radius: 10px;
    padding: 15px;
    margin: 10px 0;
}

.code-explanation {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 3px solid #28a745;
    padding: 10px;
    margin: 5px 0;
    font-size: 14px;
}

.why-badge {
    display: inline-block;
    background-color: var(--primary-color);
    color: white;
    padding: 4px 12px;
    border-radius: 12px;
    font-size: 12px;
    font-weight: bold;
    margin: 5px;
}

.example-box {
    background: linear-gradient(135deg, var(--secondary-background-color) 0%, var(--background-color) 100%);
    color: var(--text-color);
    border-radius: 8px;
    padding: 15px;
    margin: 10px 0;
}

.alert-tip {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 4px solid #17a2b8;
    padding: 12px;
    border-radius: 5px;
    margin: 8px 0;
}

.alert-warning {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 4px solid #ffc107;
    padding: 12px;
    border-radius: 5px;
    margin: 8px 0;
}

.stats-mini {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border: 1px solid var(--primary-color);
    border-radius: 8px;
    padding: 15px;
    text-align: center;
}

.stats-mini-number {
    font-size: 24px;
    font-weight: bold;
    color: var(--primary-color);
}
</style>
""", unsafe_allow_html=True)

# ============================================================================
# HEADER
# ============================================================================
st.title("📖 Streamlit Complete Reference Guide")
st.markdown("**One-page comprehensive guide with code examples, reasons, and best practices**")

# Prominent theme toggle callout
st.markdown("""
<div class="reason-box" style="background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-background-color) 100%); border: 3px solid var(--primary-color);">
    <h3 style="color: var(--text-color); margin-top: 0;">🎨 INTERACTIVE GUIDE: Toggle Theme to See Live Comparisons!</h3>
    <p style="font-size: 16px; color: var(--text-color);">
        This guide includes <strong>live visual examples</strong> showing what BREAKS vs what WORKS.<br>
        📍 <strong>Click Settings (⋮) → Theme → Toggle between Light/Dark</strong> to see:<br>
        ✅ Theme-aware components that adapt automatically<br>
        ❌ Broken components with hard-coded colors (text becomes invisible!)
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ============================================================================
# TABLE OF CONTENTS
# ============================================================================
st.sidebar.title("📑 Quick Navigation")
st.sidebar.markdown("""
Jump to section:
- [Theme-Aware CSS](#1-theme-aware-css)
- [Caching](#2-caching-performance)
- [Session State](#3-session-state)
- [Fragments](#4-fragments-partial-reruns)
- [Modern Widgets](#5-modern-widgets)
- [Data Components](#6-data-components)
- [Layout Patterns](#7-layout-patterns)
- [Forms & Validation](#8-forms-validation)
- [File Upload](#9-file-upload)
- [Best Practices](#10-best-practices)
""")

st.sidebar.divider()
st.sidebar.metric("Session Counter", st.session_state.counter)
st.sidebar.caption("This persists across reruns using session state")

# ============================================================================
# SECTION 1: THEME-AWARE CSS
# ============================================================================
st.header("1. Theme-Aware CSS", anchor="1-theme-aware-css")

st.markdown("""
<div class="reason-box">
    <h4>❓ WHY: Avoid hard-coded colors that break in dark mode</h4>
    <p>When users switch between light/dark themes, hard-coded CSS colors cause visibility issues.
    Using Streamlit's CSS variables ensures automatic adaptation.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("❌ WRONG WAY")
    st.code("""
# Hard-coded colors - breaks in dark mode
st.markdown('''
<style>
.bad-card {
    background-color: white;
    color: black;
    border: 1px solid #ccc;
}
</style>
<div class="bad-card">Text becomes invisible!</div>
''', unsafe_allow_html=True)
    """, language='python')

    st.markdown("""
    <div class="alert-warning">
        <strong>⚠️ Problem:</strong> White background stays white in dark mode, making black text unreadable.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("✅ CORRECT WAY")
    st.code("""
# Theme-aware using CSS variables
st.markdown('''
<style>
.good-card {
    background-color: var(--background-color);
    color: var(--text-color);
    border: 1px solid var(--primary-color);
}
</style>
<div class="good-card">Always readable!</div>
''', unsafe_allow_html=True)
    """, language='python')

    st.markdown("""
    <div class="alert-tip">
        <strong>✅ Solution:</strong> CSS variables automatically update when theme changes.
    </div>
    """, unsafe_allow_html=True)

st.subheader("🔴 LIVE VISUAL COMPARISON - Toggle Theme to See!")
st.markdown("**Switch between light/dark mode (Settings → Theme) to see what breaks:**")

# Add broken CSS for demonstration
st.markdown("""
<style>
/* BROKEN - Hard-coded colors */
.broken-card {
    background-color: white;
    color: black;
    border: 2px solid #cccccc;
    border-radius: 10px;
    padding: 20px;
    margin: 10px 0;
}

.broken-card h4 {
    color: #333333;
}

/* WORKING - Theme-aware */
.working-card {
    background-color: var(--background-color);
    color: var(--text-color);
    border: 2px solid var(--primary-color);
    border-radius: 10px;
    padding: 20px;
    margin: 10px 0;
}

.working-card h4 {
    color: var(--primary-color);
}
</style>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("**❌ BROKEN (Hard-coded):**")
    st.markdown("""
    <div class="broken-card">
        <h4>Hard-Coded Card</h4>
        <p>This card uses: background-color: white; color: black;</p>
        <p><strong>In dark mode, this text becomes invisible because the background stays white!</strong></p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="alert-warning">
        <strong>⚠️ Toggle to dark mode:</strong> Text disappears! White background doesn't adapt.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("**✅ WORKING (Theme-aware):**")
    st.markdown("""
    <div class="working-card">
        <h4>Theme-Aware Card</h4>
        <p>This card uses: background-color: var(--background-color); color: var(--text-color);</p>
        <p><strong>This text is always readable because colors adapt automatically!</strong></p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="alert-tip">
        <strong>✅ Toggle to dark mode:</strong> Colors adapt automatically. Always readable!
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("Available CSS Variables")

css_vars_df = pd.DataFrame({
    'Variable': [
        'var(--background-color)',
        'var(--secondary-background-color)',
        'var(--text-color)',
        'var(--primary-color)'
    ],
    'Purpose': [
        'Main app background',
        'Cards, sidebars, containers',
        'Primary text color',
        'Accent color (buttons, links)'
    ],
    'Light Mode Example': [
        '#FFFFFF',
        '#F0F2F6',
        '#31333F',
        '#FF4B4B'
    ],
    'Dark Mode Example': [
        '#0E1117',
        '#262730',
        '#FAFAFA',
        '#FF4B4B'
    ]
})

st.dataframe(css_vars_df, width='stretch', hide_index=True)

st.markdown("""
<div class="reference-card">
    <h4>📌 Live Example</h4>
    <p>This card uses <code>var(--secondary-background-color)</code> and <code>var(--text-color)</code>.
    Toggle your theme in Settings → Theme to see it adapt!</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ============================================================================
# SECTION 2: CACHING
# ============================================================================
st.header("2. Caching & Performance", anchor="2-caching-performance")

st.markdown("""
<div class="reason-box">
    <h4>❓ WHY: Prevent expensive operations from rerunning on every interaction</h4>
    <p>Streamlit reruns your entire script on every interaction. Without caching, slow operations
    (database queries, API calls, data processing) would execute repeatedly, making your app sluggish.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("@st.cache_data")
    st.markdown('<span class="why-badge">For serializable data</span>', unsafe_allow_html=True)

    st.code("""
@st.cache_data
def load_data(file_path):
    '''Returns DataFrames, lists, dicts, etc.'''
    return pd.read_csv(file_path)

@st.cache_data(ttl=3600)  # Cache for 1 hour
def fetch_api():
    '''Expires after ttl seconds'''
    return requests.get(url).json()

# Usage
df = load_data("data.csv")  # Only loads once
    """, language='python')

    st.markdown("""
    <div class="code-explanation">
        <strong>Use for:</strong> CSV loading, API calls, database queries, data transformations, ML inference
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("@st.cache_resource")
    st.markdown('<span class="why-badge">For global resources</span>', unsafe_allow_html=True)

    st.code("""
@st.cache_resource
def load_model():
    '''Returns non-serializable objects'''
    return load_ml_model()

@st.cache_resource
def get_db_connection():
    '''Shared across all users'''
    return create_connection_pool()

# Usage
model = load_model()  # Loads once, shared globally
    """, language='python')

    st.markdown("""
    <div class="code-explanation">
        <strong>Use for:</strong> ML models, database connections, file handles, thread pools
    </div>
    """, unsafe_allow_html=True)

st.subheader("🔴 Live Demo: Caching Performance")

@st.cache_data
def expensive_operation(n):
    """Simulates 2-second operation - cached after first run"""
    time.sleep(2)
    return pd.DataFrame(np.random.randn(n, 3), columns=['A', 'B', 'C'])

data_size = st.slider("Data size (change to see caching in action)", 10, 50, 20)

col1, col2 = st.columns(2)
with col1:
    if st.button("Run WITHOUT caching (slow)"):
        start = time.time()
        time.sleep(2)  # Simulate slow operation
        result = pd.DataFrame(np.random.randn(data_size, 3), columns=['A', 'B', 'C'])
        duration = time.time() - start
        st.warning(f"⏱️ Took {duration:.2f} seconds (runs every time)")

with col2:
    if st.button("Run WITH caching (fast)"):
        start = time.time()
        result = expensive_operation(data_size)
        duration = time.time() - start
        st.success(f"⚡ Took {duration:.4f} seconds (cached after first run)")

st.divider()

# ============================================================================
# SECTION 3: SESSION STATE
# ============================================================================
st.header("3. Session State", anchor="3-session-state")

st.markdown("""
<div class="reason-box">
    <h4>❓ WHY: Persist data across reruns</h4>
    <p>Without session state, variables reset on every rerun. Session state allows you to maintain
    user-specific data, form inputs, and application state across interactions.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("❌ WITHOUT Session State")
    st.code("""
# This NEVER works - resets every time
counter = 0

if st.button("Increment"):
    counter += 1  # Always resets to 0!

st.write(counter)  # Always shows 0
    """, language='python')

    st.markdown("""
    <div class="alert-warning">
        <strong>⚠️ Problem:</strong> Counter always shows 0 because it resets on every rerun.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("✅ WITH Session State")
    st.code("""
# Initialize
if 'counter' not in st.session_state:
    st.session_state.counter = 0

# Update
if st.button("Increment"):
    st.session_state.counter += 1

st.write(st.session_state.counter)  # Persists!
    """, language='python')

    st.markdown("""
    <div class="alert-tip">
        <strong>✅ Solution:</strong> Session state persists across reruns for each user session.
    </div>
    """, unsafe_allow_html=True)

st.subheader("🔴 Live Demo: Session State Comparison")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**❌ BROKEN: Without Session State**")

    # This simulates what happens without session state - it ALWAYS resets
    broken_counter = 0  # This resets to 0 on every rerun!

    if st.button("❌ Try to Increment (Broken)", key="broken_inc"):
        broken_counter += 1  # This never persists

    st.markdown(f"""
    <div class="stats-mini">
        <div class="stats-mini-number">{broken_counter}</div>
        <div>Always Shows 0 (Resets on Every Click!)</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="alert-warning">
        <strong>⚠️ Click the button:</strong> Counter NEVER increases because the variable resets!
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("**✅ WORKING: With Session State**")

    if st.button("✅ Increment (Working)", key="working_inc"):
        st.session_state.counter += 1

    st.markdown(f"""
    <div class="stats-mini">
        <div class="stats-mini-number">{st.session_state.counter}</div>
        <div>Persists Across Reruns</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="alert-tip">
        <strong>✅ Click the button:</strong> Counter increases and persists!
    </div>
    """, unsafe_allow_html=True)

st.divider()

st.subheader("🎛️ Full Session State Controls")

col1, col2, col3 = st.columns(3)

def increment():
    st.session_state.counter += 1

def decrement():
    st.session_state.counter -= 1

def reset():
    st.session_state.counter = 0

with col1:
    st.button("➕ Increment", on_click=increment, key="inc")
with col2:
    st.button("➖ Decrement", on_click=decrement, key="dec")
with col3:
    st.button("🔄 Reset", on_click=reset, key="reset")

st.markdown(f"""
<div class="stats-mini">
    <div class="stats-mini-number">{st.session_state.counter}</div>
    <div>Counter Value (persists across reruns)</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="code-explanation">
    <strong>Best Practice:</strong> Use callbacks (on_click, on_change) for cleaner state updates
</div>
""", unsafe_allow_html=True)

st.divider()

# ============================================================================
# SECTION 4: FRAGMENTS
# ============================================================================
st.header("4. Fragments (Partial Reruns)", anchor="4-fragments-partial-reruns")

st.markdown("""
<div class="reason-box">
    <h4>❓ WHY: Improve performance by rerunning only parts of your app</h4>
    <p>Normally, any interaction reruns your ENTIRE script. Fragments let you isolate sections
    that rerun independently, preventing expensive operations from executing unnecessarily.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Without Fragments")
    st.code("""
# Everything reruns on ANY interaction
expensive_data = load_huge_dataset()  # Slow!
process_data(expensive_data)  # Slow!

if st.button("Update chart"):
    st.line_chart(get_chart_data())  # Reruns ALL above
    """, language='python')

    st.markdown("""
    <div class="alert-warning">
        <strong>⚠️ Problem:</strong> Button click reruns expensive operations
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("With Fragments")
    st.code("""
# Runs once
expensive_data = load_huge_dataset()
process_data(expensive_data)

@st.fragment  # Only THIS reruns
def update_chart():
    if st.button("Update chart"):
        st.line_chart(get_chart_data())

update_chart()  # Isolated rerun
    """, language='python')

    st.markdown("""
    <div class="alert-tip">
        <strong>✅ Solution:</strong> Fragment reruns independently, expensive ops don't rerun
    </div>
    """, unsafe_allow_html=True)

st.subheader("Auto-Refresh Fragment")
st.code("""
@st.fragment(run_every="5s")  # Auto-refresh every 5 seconds
def live_metrics():
    st.metric("Active Users", get_user_count())

live_metrics()  # Updates automatically without full rerun
""", language='python')

st.subheader("🔴 Live Demo: Fragment")

@st.fragment(run_every="2s")
def live_clock():
    st.markdown(f"""
    <div class="example-box">
        <h4>🕐 Live Clock (Auto-updating)</h4>
        <p style="font-size: 20px; color: var(--primary-color);">{datetime.now().strftime("%H:%M:%S")}</p>
        <small>This fragment auto-refreshes every 2 seconds WITHOUT rerunning the entire page!</small>
    </div>
    """, unsafe_allow_html=True)

live_clock()

st.markdown("""
<div class="code-explanation">
    <strong>Use fragments for:</strong> Live dashboards, real-time data, isolated interactive sections
</div>
""", unsafe_allow_html=True)

st.divider()

# ============================================================================
# SECTION 5: MODERN WIDGETS
# ============================================================================
st.header("5. Modern Widgets (v1.37.0+)", anchor="5-modern-widgets")

st.markdown("""
<div class="reason-box">
    <h4>❓ WHY: Use modern components for better UX</h4>
    <p>New widgets provide better user experience and cleaner interfaces than older alternatives.</p>
</div>
""", unsafe_allow_html=True)

# Pills
st.subheader("st.pills - Chip Selection")
st.code("""
selected = st.pills("Choose:", ["Option A", "Option B", "Option C"])
""", language='python')

selected_lang = st.pills("Language:", ["Python", "JavaScript", "Go", "Rust"], default="Python")
st.write(f"Selected: **{selected_lang}**")

st.markdown('<div class="code-explanation"><strong>Why:</strong> Better than radio buttons for 3-6 options</div>', unsafe_allow_html=True)

# Segmented Control
st.subheader("st.segmented_control - Toggle Options")
st.code("""
view = st.segmented_control("View:", ["Grid", "List", "Table"])
""", language='python')

view_mode = st.segmented_control("View mode:", ["Compact", "Detailed", "Full"])
st.write(f"View: **{view_mode}**")

st.markdown('<div class="code-explanation"><strong>Why:</strong> Clear visual grouping of mutually exclusive options</div>', unsafe_allow_html=True)

# Toggle
st.subheader("st.toggle - Boolean Switch")
st.code("""
enabled = st.toggle("Enable feature", value=True)
""", language='python')

col1, col2 = st.columns(2)
with col1:
    feature = st.toggle("Enable notifications")
with col2:
    if feature:
        st.success("Notifications enabled")
    else:
        st.info("Notifications disabled")

st.markdown('<div class="code-explanation"><strong>Why:</strong> More intuitive than checkbox for enable/disable actions</div>', unsafe_allow_html=True)

# Dialog
st.subheader("st.dialog - Real Modal")
st.code("""
@st.dialog("Confirm")
def show_modal():
    st.write("Are you sure?")
    if st.button("Yes"):
        st.rerun()

if st.button("Delete"):
    show_modal()
""", language='python')

@st.dialog("Example Dialog")
def example_dialog():
    st.write("This is a real modal dialog that overlays the app!")
    if st.button("Close"):
        st.rerun()

if st.button("Open Dialog Demo"):
    example_dialog()

st.markdown('<div class="code-explanation"><strong>Why:</strong> Built-in modal functionality, better than custom CSS overlays</div>', unsafe_allow_html=True)

st.divider()

# ============================================================================
# SECTION 6: DATA COMPONENTS
# ============================================================================
st.header("6. Data Components", anchor="6-data-components")

st.markdown("""
<div class="reason-box">
    <h4>❓ WHY: Configure data display for better readability and interaction</h4>
    <p>Column configuration makes data tables more readable and professional.</p>
</div>
""", unsafe_allow_html=True)

# Sample data
@st.cache_data
def get_sample_data():
    return pd.DataFrame({
        'Product': ['Laptop', 'Mouse', 'Keyboard'],
        'Price': [999.99, 29.99, 79.99],
        'Stock': [15, 50, 30],
        'Rating': [4.5, 4.0, 4.2],
        'Available': [True, True, False]
    })

df = get_sample_data()

st.subheader("Column Configuration")
st.code("""
st.dataframe(df, column_config={
    "Price": st.column_config.NumberColumn("Price", format="$%.2f"),
    "Rating": st.column_config.NumberColumn("Rating", format="⭐ %.1f"),
    "Stock": st.column_config.ProgressColumn("Stock", min_value=0, max_value=100)
})
""", language='python')

st.dataframe(
    df,
    width='stretch',
    column_config={
        "Price": st.column_config.NumberColumn("Price", format="$%.2f"),
        "Rating": st.column_config.NumberColumn("Rating", format="⭐ %.1f"),
        "Stock": st.column_config.ProgressColumn("Stock Level", min_value=0, max_value=100, format="%d units"),
        "Available": st.column_config.CheckboxColumn("In Stock")
    },
    hide_index=True
)

st.markdown('<div class="code-explanation"><strong>Why:</strong> Professional formatting, better UX, visual progress indicators</div>', unsafe_allow_html=True)

st.subheader("Data Editor (Editable Table)")
st.code("""
edited_df = st.data_editor(df, num_rows="dynamic")
if not edited_df.equals(df):
    st.info("Changes detected!")
""", language='python')

st.markdown('<div class="code-explanation"><strong>Why:</strong> Let users edit data directly, dynamic row addition/deletion</div>', unsafe_allow_html=True)

st.divider()

# ============================================================================
# SECTION 7: LAYOUT PATTERNS
# ============================================================================
st.header("7. Layout Patterns", anchor="7-layout-patterns")

st.markdown("""
<div class="reason-box">
    <h4>❓ WHY: Organize content for better readability</h4>
    <p>Proper layout prevents cluttered UIs and improves user experience.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Columns")
st.code("""
col1, col2, col3 = st.columns(3)  # Equal width
col1, col2 = st.columns([2, 1])   # 2:1 ratio
col1, col2 = st.columns(2, gap="large")  # Custom gap
""", language='python')

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Users", "1,234")
with col2:
    st.metric("Revenue", "$45K")
with col3:
    st.metric("Growth", "23%")

st.markdown('<div class="code-explanation"><strong>Why:</strong> Side-by-side layout, responsive design, better space utilization</div>', unsafe_allow_html=True)

st.subheader("Tabs")
st.code("""
tab1, tab2 = st.tabs(["Overview", "Details"])
with tab1:
    st.write("Overview content")
with tab2:
    st.write("Details content")
""", language='python')

st.markdown('<div class="code-explanation"><strong>Why:</strong> Organize related content without scrolling, cleaner interface</div>', unsafe_allow_html=True)

st.subheader("Expander")
st.code("""
with st.expander("Show details"):
    st.write("Hidden content")
""", language='python')

with st.expander("Click to see advanced options"):
    st.write("These options are hidden by default to avoid clutter")
    st.slider("Advanced setting", 0, 100, 50)

st.markdown('<div class="code-explanation"><strong>Why:</strong> Hide optional/advanced content, reduce visual clutter</div>', unsafe_allow_html=True)

st.divider()

# ============================================================================
# SECTION 8: FORMS & VALIDATION
# ============================================================================
st.header("8. Forms & Validation", anchor="8-forms-validation")

st.markdown("""
<div class="reason-box">
    <h4>❓ WHY: Batch input submission and validate data</h4>
    <p>Forms prevent reruns on every input change, improving UX. Validation ensures data quality.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Form Pattern")
st.code("""
with st.form("my_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    submitted = st.form_submit_button("Submit")

    if submitted:
        if name and email:
            st.success("Form submitted!")
        else:
            st.error("Please fill all fields")
""", language='python')

with st.form("demo_form"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Name")
    with col2:
        email = st.text_input("Email")

    submitted = st.form_submit_button("Submit")

    if submitted:
        if name and email:
            st.success(f"✅ Submitted: {name} ({email})")
        else:
            st.error("❌ Please fill all fields")

st.markdown("""
<div class="code-explanation">
    <strong>Why forms:</strong> App doesn't rerun until submit, better for multi-field input<br>
    <strong>Why validation:</strong> Prevent invalid data, better error messages
</div>
""", unsafe_allow_html=True)

st.divider()

# ============================================================================
# SECTION 9: FILE UPLOAD
# ============================================================================
st.header("9. File Upload", anchor="9-file-upload")

st.markdown("""
<div class="reason-box">
    <h4>❓ WHY: Cache file processing for performance</h4>
    <p>File uploads can be large. Caching prevents reprocessing on every rerun.</p>
</div>
""", unsafe_allow_html=True)

st.code("""
uploaded_file = st.file_uploader("Upload CSV", type=['csv'])

if uploaded_file:
    @st.cache_data
    def load_file(file):
        return pd.read_csv(file)

    df = load_file(uploaded_file)  # Cached!
    st.dataframe(df)
""", language='python')

uploaded = st.file_uploader("Try uploading a CSV", type=['csv'])

if uploaded:
    @st.cache_data
    def process_upload(file):
        return pd.read_csv(file)

    try:
        data = process_upload(uploaded)
        st.success(f"✅ Loaded {len(data)} rows")
        st.dataframe(data.head(), width='stretch')
    except Exception as e:
        st.error(f"❌ Error: {e}")

st.markdown('<div class="code-explanation"><strong>Why:</strong> Caching prevents re-reading file on every interaction</div>', unsafe_allow_html=True)

st.divider()

# ============================================================================
# SECTION 10: BEST PRACTICES SUMMARY
# ============================================================================
st.header("10. Best Practices Summary", anchor="10-best-practices")

best_practices = pd.DataFrame({
    'Category': [
        'Page Config',
        'CSS Styling',
        'Caching',
        'State Management',
        'Performance',
        'Layout',
        'Data Display',
        'Forms',
        'Security'
    ],
    '✅ DO': [
        'Use st.set_page_config() as FIRST command',
        'Use var(--background-color) and CSS variables',
        'Use @st.cache_data for data, @st.cache_resource for models',
        'Use st.session_state to persist data across reruns',
        'Use @st.fragment for partial reruns, expensive ops outside fragments',
        'Use columns, tabs, expanders to organize content',
        'Use column_config for professional data tables',
        'Use st.form to batch inputs, validate before processing',
        'Store secrets in .streamlit/secrets.toml, never hardcode'
    ],
    '❌ DON\'T': [
        'Use st.write() before st.set_page_config()',
        'Hard-code colors like background-color: white',
        'Run expensive operations without caching',
        'Use global variables to store state (resets on rerun)',
        'Put heavy operations inside fragments, nest buttons',
        'Put everything in one long column',
        'Show raw dataframes without formatting',
        'Rerun entire app on every input change',
        'Commit secrets to git, use f-strings with user input in SQL'
    ]
})

st.dataframe(best_practices, width='stretch', hide_index=True)

# ============================================================================
# COMMON PATTERNS REFERENCE
# ============================================================================
st.subheader("Common Patterns Quick Reference")

patterns_code = """
# 1. INITIALIZE SESSION STATE
if 'key' not in st.session_state:
    st.session_state.key = default_value

# 2. CALLBACK PATTERN
def update_state():
    st.session_state.counter += 1

st.button("Click", on_click=update_state)

# 3. CACHING DATA
@st.cache_data
def load_data(path):
    return pd.read_csv(path)

# 4. CACHING RESOURCES
@st.cache_resource
def load_model():
    return load_ml_model()

# 5. FRAGMENTS
@st.fragment(run_every="10s")
def auto_refresh():
    st.metric("Live Data", get_data())

# 6. FORM WITH VALIDATION
with st.form("form_key"):
    input_val = st.text_input("Value")
    submitted = st.form_submit_button("Submit")
    if submitted and input_val:
        process(input_val)

# 7. FILE UPLOAD
uploaded = st.file_uploader("File", type=['csv'])
if uploaded:
    @st.cache_data
    def process(file):
        return pd.read_csv(file)
    df = process(uploaded)

# 8. THEME-AWARE CSS
st.markdown('''
<style>
.card {
    background-color: var(--background-color);
    color: var(--text-color);
}
</style>
''', unsafe_allow_html=True)

# 9. COLUMN CONFIG
st.dataframe(df, column_config={
    "price": st.column_config.NumberColumn("Price", format="$%.2f"),
    "rating": st.column_config.ProgressColumn("Rating", min_value=0, max_value=5)
})

# 10. ERROR HANDLING
try:
    result = risky_operation()
    st.success("Success!")
except Exception as e:
    st.error(f"Error: {e}")
"""

st.code(patterns_code, language='python')

# ============================================================================
# FOOTER
# ============================================================================
st.divider()
st.markdown("""
<div class="reference-card">
    <h4>📚 Additional Resources</h4>
    <ul>
        <li>Full documentation: <code>STREAMLIT_BEST_PRACTICES.md</code></li>
        <li>CSS theming guide: <code>THEME_AWARE_CSS_GUIDE.md</code></li>
        <li>Interactive demo: <code>theme_aware_app.py</code></li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.caption("💡 **Tip:** Bookmark this page for quick reference. Toggle theme (Settings → Theme) to test CSS variables!")
st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
