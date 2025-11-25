import streamlit as st
import pandas as pd
import numpy as np
import time
from datetime import datetime

# Page configuration - MUST be first
st.set_page_config(
    page_title="Streamlit Comprehensive Demo",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'counter' not in st.session_state:
    st.session_state.counter = 0
if 'form_submitted' not in st.session_state:
    st.session_state.form_submitted = False
if 'uploaded_data' not in st.session_state:
    st.session_state.uploaded_data = None

# Custom CSS using Streamlit's theme variables
st.markdown("""
<style>
/* Theme-aware custom card */
.custom-card {
    background-color: var(--background-color);
    color: var(--text-color);
    border: 2px solid var(--primary-color);
    border-radius: 15px;
    padding: 25px;
    margin: 15px 0;
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
}

.custom-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
}

.custom-card h3 {
    color: var(--primary-color);
    margin-top: 0;
}

/* Info card with secondary background */
.info-card {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 4px solid var(--primary-color);
    border-radius: 8px;
    padding: 20px;
    margin: 15px 0;
}

/* Custom modal/dialog style */
.custom-modal {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border: 1px solid var(--primary-color);
    border-radius: 12px;
    padding: 30px;
    margin: 20px auto;
    max-width: 600px;
    box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
}

.custom-modal h2 {
    color: var(--primary-color);
    border-bottom: 2px solid var(--primary-color);
    padding-bottom: 10px;
}

/* Badge style */
.custom-badge {
    display: inline-block;
    background-color: var(--primary-color);
    color: white;
    padding: 5px 15px;
    border-radius: 20px;
    font-size: 14px;
    font-weight: bold;
    margin: 5px;
}

/* Stats card */
.stats-card {
    background: linear-gradient(135deg, var(--secondary-background-color) 0%, var(--background-color) 100%);
    color: var(--text-color);
    border-radius: 10px;
    padding: 20px;
    text-align: center;
    border: 1px solid var(--primary-color);
}

.stats-number {
    font-size: 36px;
    font-weight: bold;
    color: var(--primary-color);
}

.stats-label {
    color: var(--text-color);
    font-size: 14px;
    margin-top: 5px;
}

/* Alert boxes */
.alert-success {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 4px solid #28a745;
    padding: 15px;
    border-radius: 5px;
    margin: 10px 0;
}

.alert-warning {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 4px solid #ffc107;
    padding: 15px;
    border-radius: 5px;
    margin: 10px 0;
}

.alert-info {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 4px solid #17a2b8;
    padding: 15px;
    border-radius: 5px;
    margin: 10px 0;
}

.alert-danger {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 4px solid #dc3545;
    padding: 15px;
    border-radius: 5px;
    margin: 10px 0;
}

/* Data table custom styling */
.themed-table {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-radius: 8px;
    padding: 10px;
}

/* Progress bar container */
.progress-container {
    background-color: var(--secondary-background-color);
    border-radius: 10px;
    padding: 15px;
    margin: 10px 0;
}
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.title("🎨 Navigation")
    st.markdown("---")

    page = st.radio(
        "Select Section:",
        [
            "🏠 Overview",
            "🎨 Theme-Aware CSS",
            "🚀 Modern Widgets",
            "⚡ Fragments & Performance",
            "💾 Caching & State",
            "📊 Data Components",
            "📁 File Upload Demo",
            "🔧 Interactive Playground"
        ]
    )

    st.markdown("---")
    st.caption("💡 **Tip:** Toggle theme in Settings (⋮) → Theme")

    # Live stats in sidebar
    st.markdown("### 📈 Live Stats")
    st.metric("Session Counter", st.session_state.counter)
    st.metric("Current Time", datetime.now().strftime("%H:%M:%S"))

# Main content area
st.title("🎨 Streamlit Comprehensive Demo")
st.markdown("**A complete showcase of theme-aware components and modern Streamlit features**")

# ============================================================================
# OVERVIEW PAGE
# ============================================================================
if page == "🏠 Overview":
    st.header("Welcome to the Comprehensive Streamlit Demo!")

    st.markdown("""
    This demo showcases:
    - ✅ **Theme-aware CSS** - Components that adapt to light/dark mode
    - ✅ **Modern Streamlit widgets** - Latest UI components
    - ✅ **Fragments** - Partial reruns for better performance
    - ✅ **Caching** - Data and resource caching strategies
    - ✅ **State management** - Session state patterns
    - ✅ **Data handling** - Interactive tables and charts
    - ✅ **Best practices** - Production-ready patterns
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="custom-card">
            <h3>🎨 Theme-Aware</h3>
            <p>All custom components automatically adapt when you switch between light and dark modes.</p>
            <span class="custom-badge">CSS Variables</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="custom-card">
            <h3>⚡ High Performance</h3>
            <p>Utilizes fragments and caching for optimal app performance and user experience.</p>
            <span class="custom-badge">Optimized</span>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="custom-card">
            <h3>🚀 Modern Features</h3>
            <p>Showcases the latest Streamlit 1.37.0+ features and best practices.</p>
            <span class="custom-badge">Up-to-date</span>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("📋 Quick Start")
    st.markdown("""
    <div class="info-card">
        <h3>How to Use This Demo</h3>
        <ol>
            <li>Use the sidebar to navigate between different sections</li>
            <li>Toggle between light/dark mode to see theme adaptation</li>
            <li>Interact with widgets and components</li>
            <li>Check the code documentation for implementation details</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# THEME-AWARE CSS PAGE
# ============================================================================
elif page == "🎨 Theme-Aware CSS":
    st.header("Theme-Aware Custom Components")
    st.markdown("Toggle between light/dark mode in Settings to see components adapt!")

    # Custom Cards
    st.subheader("1. Custom Cards")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="custom-card">
            <h3>🚀 Feature Card</h3>
            <p>This card automatically adapts to your theme! The background, text, and border colors all use Streamlit's CSS variables.</p>
            <span class="custom-badge">Theme-Aware</span>
            <span class="custom-badge">Responsive</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>💡 Info Card</h3>
            <p>This uses the secondary background color, which also adapts to the theme. Notice how the left border maintains visibility in both modes!</p>
        </div>
        """, unsafe_allow_html=True)

    # Stats cards
    st.subheader("2. Statistics Dashboard")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="stats-card">
            <div class="stats-number">1,234</div>
            <div class="stats-label">Total Users</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="stats-card">
            <div class="stats-number">89%</div>
            <div class="stats-label">Success Rate</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stats-card">
            <div class="stats-number">$45K</div>
            <div class="stats-label">Revenue</div>
        </div>
        """, unsafe_allow_html=True)

    # Alert boxes
    st.subheader("3. Alert Components")
    st.markdown("""
    <div class="alert-success">
        <strong>✅ Success!</strong> This is a success alert that adapts to your theme.
    </div>

    <div class="alert-warning">
        <strong>⚠️ Warning!</strong> This warning alert also respects theme colors.
    </div>

    <div class="alert-info">
        <strong>ℹ️ Info:</strong> All these components use CSS variables for theme compatibility.
    </div>

    <div class="alert-danger">
        <strong>❌ Error!</strong> Error alerts maintain visibility in both themes.
    </div>
    """, unsafe_allow_html=True)

    # CSS Variables reference
    st.subheader("4. CSS Variables Reference")
    st.markdown("""
    <div class="info-card">
        <h3>📋 Available CSS Variables</h3>
        <p>Use these variables in your custom CSS to make components theme-aware:</p>
        <ul>
            <li><code>var(--background-color)</code> - Main background</li>
            <li><code>var(--secondary-background-color)</code> - Cards, sidebars</li>
            <li><code>var(--text-color)</code> - Primary text color</li>
            <li><code>var(--primary-color)</code> - Accent/brand color</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# MODERN WIDGETS PAGE
# ============================================================================
elif page == "🚀 Modern Widgets":
    st.header("Modern Streamlit Widgets (v1.37.0+)")
    st.markdown("Explore the latest Streamlit widgets with theme-aware styling")

    # Pills
    st.subheader("1. Pills (Chip Selection)")
    selected_language = st.pills(
        "Choose your favorite language:",
        ["Python", "JavaScript", "Go", "Rust", "TypeScript"],
        selection_mode="single",
        default="Python"
    )
    st.write(f"You selected: **{selected_language}**")

    st.divider()

    # Segmented Control
    st.subheader("2. Segmented Control")
    view_mode = st.segmented_control(
        "Select view mode:",
        ["Grid", "List", "Card", "Table"],
        default="Grid"
    )
    st.write(f"Current view: **{view_mode}**")

    st.divider()

    # Toggle
    st.subheader("3. Toggle Switch")
    col1, col2 = st.columns(2)
    with col1:
        feature_enabled = st.toggle("Enable Feature", value=True)
        notifications = st.toggle("Enable Notifications")
    with col2:
        if feature_enabled:
            st.success("Feature is enabled!")
        else:
            st.info("Feature is disabled")

    st.divider()

    # Feedback
    st.subheader("4. Feedback Widget")
    col1, col2 = st.columns(2)
    with col1:
        st.write("Rate this demo:")
        sentiment = st.feedback("thumbs")
        if sentiment is not None:
            st.write(f"Thanks for your feedback: {'👍' if sentiment == 1 else '👎'}")

    with col2:
        st.write("How was your experience?")
        faces_feedback = st.feedback("faces")
        if faces_feedback is not None:
            emotions = ["😞", "😐", "🙂", "😊", "😄"]
            st.write(f"You selected: {emotions[faces_feedback]}")

    st.divider()

    # Popover
    st.subheader("5. Popover")
    col1, col2 = st.columns([3, 1])
    with col1:
        st.write("Popovers are great for additional options without cluttering the UI")
    with col2:
        with st.popover("⚙️ Settings"):
            st.checkbox("Option 1")
            st.checkbox("Option 2")
            st.slider("Value", 0, 100, 50)
            if st.button("Apply"):
                st.success("Settings applied!")

    st.divider()

    # Dialog (Modal)
    st.subheader("6. Dialog (Real Modal)")

    @st.dialog("🎯 Confirm Action")
    def show_dialog():
        st.write("This is a real Streamlit dialog!")
        st.markdown("""
        Unlike the styled div, this is a native `st.dialog` that:
        - Overlays the main app
        - Has built-in close functionality
        - Can contain any Streamlit components
        """)

        name = st.text_input("Enter your name:")
        if st.button("Submit"):
            if name:
                st.session_state.dialog_name = name
                st.success(f"Hello, {name}!")
                st.rerun()
            else:
                st.error("Please enter a name")

    if st.button("Open Dialog"):
        show_dialog()

    if 'dialog_name' in st.session_state:
        st.info(f"Last dialog input: **{st.session_state.dialog_name}**")

# ============================================================================
# FRAGMENTS & PERFORMANCE PAGE
# ============================================================================
elif page == "⚡ Fragments & Performance":
    st.header("Fragments for Better Performance")
    st.markdown("Fragments allow partial reruns without executing the entire script")

    st.subheader("1. Auto-Refreshing Fragment")
    st.write("This section updates every 2 seconds without rerunning the whole app:")

    @st.fragment(run_every="2s")
    def live_clock():
        st.markdown("""
        <div class="info-card">
            <h3>🕐 Live Clock</h3>
            <p style="font-size: 24px; color: var(--primary-color);">""" +
            datetime.now().strftime("%H:%M:%S") +
            """</p>
            <p>This updates automatically every 2 seconds!</p>
        </div>
        """, unsafe_allow_html=True)

    live_clock()

    st.divider()

    st.subheader("2. Interactive Fragment (Independent Rerun)")
    st.write("Click the button below - only the fragment reruns, not the entire page!")

    @st.fragment
    def interactive_counter():
        if 'fragment_counter' not in st.session_state:
            st.session_state.fragment_counter = 0

        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("➕ Increment", key="frag_inc"):
                st.session_state.fragment_counter += 1
        with col2:
            if st.button("➖ Decrement", key="frag_dec"):
                st.session_state.fragment_counter -= 1
        with col3:
            if st.button("🔄 Reset", key="frag_reset"):
                st.session_state.fragment_counter = 0

        st.markdown(f"""
        <div class="stats-card">
            <div class="stats-number">{st.session_state.fragment_counter}</div>
            <div class="stats-label">Fragment Counter</div>
        </div>
        """, unsafe_allow_html=True)

    interactive_counter()

    st.divider()

    st.subheader("3. Live Chart Fragment")

    @st.fragment(run_every="3s")
    def live_chart():
        # Generate random data
        chart_data = pd.DataFrame(
            np.random.randn(20, 3),
            columns=['A', 'B', 'C']
        )
        st.line_chart(chart_data)
        st.caption("Chart updates every 3 seconds")

    live_chart()

    st.info("**Performance Benefit:** These fragments rerun independently, keeping the rest of your app fast!")

# ============================================================================
# CACHING & STATE PAGE
# ============================================================================
elif page == "💾 Caching & State":
    st.header("Caching & State Management")

    # Caching Demo
    st.subheader("1. Caching with @st.cache_data")

    @st.cache_data
    def expensive_computation(n):
        """Simulates expensive computation - cached for performance"""
        time.sleep(2)  # Simulate slow operation
        return pd.DataFrame({
            'x': range(n),
            'y': np.random.randn(n),
            'z': np.random.randn(n)
        })

    col1, col2 = st.columns(2)
    with col1:
        data_size = st.slider("Data size", 10, 100, 50)
    with col2:
        st.write(f"Generating {data_size} rows...")

    # First call will take 2 seconds, subsequent calls are instant
    with st.spinner("Computing... (first time takes 2 seconds)"):
        cached_data = expensive_computation(data_size)

    st.success("✅ Data loaded! (Try changing the slider - same value returns instantly from cache)")
    st.dataframe(cached_data.head(), width='stretch')

    st.divider()

    # Session State Demo
    st.subheader("2. Session State Management")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>Counter Example</h3>
        </div>
        """, unsafe_allow_html=True)

        def increment():
            st.session_state.counter += 1

        def decrement():
            st.session_state.counter -= 1

        def reset():
            st.session_state.counter = 0

        btn_col1, btn_col2, btn_col3 = st.columns(3)
        with btn_col1:
            st.button("➕", on_click=increment, key="inc_btn")
        with btn_col2:
            st.button("➖", on_click=decrement, key="dec_btn")
        with btn_col3:
            st.button("🔄", on_click=reset, key="reset_btn")

        st.markdown(f"""
        <div class="stats-card">
            <div class="stats-number">{st.session_state.counter}</div>
            <div class="stats-label">Global Counter</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>Form with State</h3>
        </div>
        """, unsafe_allow_html=True)

        with st.form("my_form"):
            name = st.text_input("Name")
            email = st.text_input("Email")
            submitted = st.form_submit_button("Submit")

            if submitted:
                if name and email:
                    st.session_state.form_data = {'name': name, 'email': email}
                    st.session_state.form_submitted = True
                    st.success("Form submitted!")
                else:
                    st.error("Please fill all fields")

        if st.session_state.form_submitted and 'form_data' in st.session_state:
            st.info(f"Submitted: {st.session_state.form_data['name']} ({st.session_state.form_data['email']})")

# ============================================================================
# DATA COMPONENTS PAGE
# ============================================================================
elif page == "📊 Data Components":
    st.header("Interactive Data Components")

    # Sample data
    @st.cache_data
    def load_sample_data():
        return pd.DataFrame({
            'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones'],
            'Price': [999.99, 29.99, 79.99, 299.99, 149.99],
            'Stock': [15, 50, 30, 8, 25],
            'Rating': [4.5, 4.0, 4.2, 4.8, 4.3],
            'Category': ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Audio'],
            'Available': [True, True, True, False, True]
        })

    df = load_sample_data()

    # Interactive DataFrame
    st.subheader("1. Interactive DataFrame")
    st.dataframe(
        df,
        width='stretch',
        column_config={
            "Price": st.column_config.NumberColumn(
                "Price",
                format="$%.2f"
            ),
            "Rating": st.column_config.NumberColumn(
                "Rating",
                format="⭐ %.1f"
            ),
            "Stock": st.column_config.ProgressColumn(
                "Stock Level",
                min_value=0,
                max_value=100,
                format="%d units"
            ),
            "Available": st.column_config.CheckboxColumn(
                "In Stock"
            )
        }
    )

    st.divider()

    # Data Editor
    st.subheader("2. Editable Data Table")
    st.write("Edit the data below and see changes in real-time:")

    edited_df = st.data_editor(
        df,
        num_rows="dynamic",
        column_config={
            "Price": st.column_config.NumberColumn(
                "Price",
                min_value=0,
                format="$%.2f"
            ),
            "Category": st.column_config.SelectboxColumn(
                "Category",
                options=["Electronics", "Accessories", "Audio", "Other"]
            ),
            "Rating": st.column_config.NumberColumn(
                "Rating",
                min_value=0,
                max_value=5,
                step=0.1,
                format="%.1f ⭐"
            )
        },
        width='stretch'
    )

    if not edited_df.equals(df):
        st.info("📝 You've made changes to the data!")

    st.divider()

    # Charts
    st.subheader("3. Data Visualization")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Price Comparison**")
        st.bar_chart(df.set_index('Product')['Price'])

    with col2:
        st.write("**Stock Levels**")
        st.bar_chart(df.set_index('Product')['Stock'])

    # Metrics
    st.subheader("4. Metrics Display")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Products", len(df))
    with col2:
        st.metric("Avg Price", f"${df['Price'].mean():.2f}")
    with col3:
        st.metric("Total Stock", df['Stock'].sum())
    with col4:
        st.metric("Avg Rating", f"{df['Rating'].mean():.2f} ⭐")

# ============================================================================
# FILE UPLOAD PAGE
# ============================================================================
elif page == "📁 File Upload Demo":
    st.header("File Upload with Theme-Aware Styling")

    st.markdown("""
    <div class="info-card">
        <h3>📤 Upload a CSV File</h3>
        <p>Upload a CSV file to see theme-aware data display and processing.</p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader("Choose a CSV file", type=['csv'])

    if uploaded_file is not None:
        @st.cache_data
        def load_csv(file):
            return pd.read_csv(file)

        try:
            df = load_csv(uploaded_file)
            st.session_state.uploaded_data = df

            st.markdown("""
            <div class="alert-success">
                <strong>✅ File uploaded successfully!</strong>
            </div>
            """, unsafe_allow_html=True)

            # File info
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Rows", len(df))
            with col2:
                st.metric("Columns", len(df.columns))
            with col3:
                st.metric("Size", f"{uploaded_file.size / 1024:.1f} KB")

            st.divider()

            # Data preview
            st.subheader("Data Preview")
            st.dataframe(df.head(10), width='stretch')

            # Column statistics
            st.subheader("Column Information")
            col_info = pd.DataFrame({
                'Column': df.columns,
                'Type': df.dtypes.astype(str),
                'Non-Null': df.count(),
                'Null': df.isnull().sum()
            })
            st.dataframe(col_info, width='stretch')

            # Download processed data
            st.divider()
            st.subheader("Download Processed Data")
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name="processed_data.csv",
                mime="text/csv"
            )

        except Exception as e:
            st.markdown(f"""
            <div class="alert-danger">
                <strong>❌ Error loading file:</strong> {str(e)}
            </div>
            """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="alert-info">
            <strong>ℹ️ No file uploaded yet.</strong> Upload a CSV file to get started.
        </div>
        """, unsafe_allow_html=True)

        # Show sample data option
        if st.button("Use Sample Data"):
            sample_df = pd.DataFrame({
                'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
                'Age': [25, 30, 35, 28, 32],
                'City': ['New York', 'London', 'Paris', 'Tokyo', 'Sydney'],
                'Salary': [50000, 60000, 55000, 65000, 58000]
            })
            st.session_state.uploaded_data = sample_df
            st.rerun()

# ============================================================================
# INTERACTIVE PLAYGROUND PAGE
# ============================================================================
elif page == "🔧 Interactive Playground":
    st.header("Interactive Component Playground")
    st.write("Build and customize your own theme-aware components!")

    # Card Builder
    st.subheader("Custom Card Builder")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.write("**Customize Your Card:**")
        card_title = st.text_input("Card Title", "My Custom Card")
        card_content = st.text_area("Card Content", "This is my theme-aware custom card!")
        card_emoji = st.text_input("Emoji", "🎨")
        badge_text = st.text_input("Badge Text", "Custom")

        card_style = st.selectbox(
            "Card Style",
            ["custom-card", "info-card", "stats-card"]
        )

    with col2:
        st.write("**Preview:**")
        if card_style == "stats-card":
            st.markdown(f"""
            <div class="{card_style}">
                <div class="stats-number">{card_emoji}</div>
                <div class="stats-label">{card_title}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="{card_style}">
                <h3>{card_emoji} {card_title}</h3>
                <p>{card_content}</p>
                <span class="custom-badge">{badge_text}</span>
            </div>
            """, unsafe_allow_html=True)

    st.divider()

    # Alert Builder
    st.subheader("Custom Alert Builder")

    col1, col2 = st.columns([1, 1])

    with col1:
        alert_type = st.selectbox(
            "Alert Type",
            ["success", "warning", "info", "danger"]
        )
        alert_text = st.text_input("Alert Message", "This is a custom alert!")

        emoji_map = {
            "success": "✅",
            "warning": "⚠️",
            "info": "ℹ️",
            "danger": "❌"
        }

    with col2:
        st.write("**Preview:**")
        st.markdown(f"""
        <div class="alert-{alert_type}">
            <strong>{emoji_map[alert_type]} {alert_type.title()}!</strong> {alert_text}
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # CSS Code Generator
    st.subheader("Generated CSS Code")
    st.write("Copy this code to use in your own Streamlit app:")

    css_code = f"""
    st.markdown('''
    <style>
    .my-custom-component {{
        background-color: var(--background-color);
        color: var(--text-color);
        border: 2px solid var(--primary-color);
        border-radius: 10px;
        padding: 20px;
    }}
    </style>

    <div class="my-custom-component">
        <h3>Your Content Here</h3>
    </div>
    ''', unsafe_allow_html=True)
    """

    st.code(css_code, language='python')

# Footer
st.divider()
st.caption("💡 **Tip:** Toggle between light/dark mode in Settings (⋮ → Theme) to see all components adapt!")
st.caption("📚 **Documentation:** Check THEME_AWARE_CSS_GUIDE.md and STREAMLIT_BEST_PRACTICES.md for more details")
