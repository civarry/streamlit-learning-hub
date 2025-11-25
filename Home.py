import streamlit as st

# Must be the first Streamlit command
st.set_page_config(
    page_title="Streamlit Learning Hub",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS using theme variables
st.markdown("""
<style>
.hero-card {
    background: linear-gradient(135deg, var(--primary-color) 0%, var(--secondary-background-color) 100%);
    color: var(--text-color);
    border-radius: 15px;
    padding: 40px;
    margin: 20px 0;
    text-align: center;
}

.feature-card {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border-left: 4px solid var(--primary-color);
    border-radius: 10px;
    padding: 25px;
    margin: 15px 0;
    transition: transform 0.3s ease;
}

.feature-card:hover {
    transform: translateY(-5px);
}

.info-box {
    background-color: var(--background-color);
    color: var(--text-color);
    border: 2px solid var(--primary-color);
    border-radius: 10px;
    padding: 20px;
    margin: 15px 0;
}

.badge {
    display: inline-block;
    background-color: var(--primary-color);
    color: white;
    padding: 5px 15px;
    border-radius: 15px;
    font-size: 12px;
    font-weight: bold;
    margin: 5px;
}
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class="hero-card">
    <h1 style="margin: 0; font-size: 3em;">🚀 Streamlit Learning Hub</h1>
    <p style="font-size: 1.3em; margin-top: 10px;">
        Master Streamlit with comprehensive guides, best practices, and interactive demos
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Overview
st.header("📚 What You'll Learn")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <h3>🎨 Theme-Aware CSS</h3>
        <p>Learn how to create custom components that adapt to light/dark themes using CSS variables.</p>
        <span class="badge">Essential</span>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <h3>⚡ Performance</h3>
        <p>Master caching, fragments, and optimization techniques for lightning-fast apps.</p>
        <span class="badge">Advanced</span>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <h3>🚀 Modern Features</h3>
        <p>Explore the latest Streamlit widgets, dialogs, and interactive components.</p>
        <span class="badge">v1.37.0+</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# App Navigation
st.header("🎯 Choose Your Learning Path")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📖 Reference Guide")
    st.markdown("""
    <div class="info-box">
        <p><strong>Best for:</strong> Quick lookups and code examples</p>
        <p><strong>Contains:</strong></p>
        <ul>
            <li>✅ DO vs ❌ DON'T comparisons</li>
            <li>Live broken/working examples</li>
            <li>Copy-paste ready code</li>
            <li>Performance patterns</li>
            <li>10 comprehensive sections</li>
        </ul>
        <p><strong>🎨 Interactive:</strong> Toggle theme to see what breaks!</p>
    </div>
    """, unsafe_allow_html=True)

    st.page_link("pages/1_📖_Reference_Guide.py", label="📖 Open Reference Guide", icon="📖")

with col2:
    st.subheader("🎨 Comprehensive Demo")
    st.markdown("""
    <div class="info-box">
        <p><strong>Best for:</strong> Hands-on exploration and testing</p>
        <p><strong>Contains:</strong></p>
        <ul>
            <li>8 interactive sections</li>
            <li>Live fragments & auto-refresh</li>
            <li>File upload demos</li>
            <li>Data editor examples</li>
            <li>Interactive playground</li>
        </ul>
        <p><strong>⚡ Features:</strong> Auto-updating components & real dialogs!</p>
    </div>
    """, unsafe_allow_html=True)

    st.page_link("pages/2_🎨_Comprehensive_Demo.py", label="🎨 Open Interactive Demo", icon="🎨")

st.markdown("---")

# Documentation Section
st.header("📄 Documentation Files")

st.write("Additional markdown documentation for offline reference:")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **📘 THEME_AWARE_CSS_GUIDE.md**
    - Complete CSS variable reference
    - Before/after examples
    - Common pitfalls
    - Testing checklist
    """)

with col2:
    st.markdown("""
    **📗 STREAMLIT_BEST_PRACTICES.md**
    - Production-ready patterns
    - Caching strategies
    - Security best practices
    - Deployment guide
    """)

st.markdown("---")

# Quick Start
st.header("🚀 Quick Start")

st.markdown("""
<div class="info-box">
    <h3>First Time Here?</h3>
    <ol>
        <li><strong>Start with the Reference Guide</strong> - Get familiar with core concepts</li>
        <li><strong>Toggle your theme</strong> (Settings → Theme) - See the visual comparisons</li>
        <li><strong>Try the Interactive Demo</strong> - Explore live components</li>
        <li><strong>Read the markdown docs</strong> - Deep dive into specific topics</li>
    </ol>
</div>
""", unsafe_allow_html=True)

# Features Covered
st.markdown("---")
st.header("📋 Topics Covered")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    **Basics**
    - Page Config
    - Layouts
    - Widgets
    - Forms
    """)

with col2:
    st.markdown("""
    **Performance**
    - Caching
    - Fragments
    - State Management
    - Optimization
    """)

with col3:
    st.markdown("""
    **Styling**
    - Theme-aware CSS
    - Custom components
    - Responsive design
    - Dark mode
    """)

with col4:
    st.markdown("""
    **Advanced**
    - File uploads
    - Data editing
    - Real-time updates
    - Dialogs & modals
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: var(--text-color); opacity: 0.7;">
    <p>Built with Streamlit v1.37.0+ | All components are theme-aware</p>
    <p>💡 <strong>Tip:</strong> Try switching between light and dark mode to see all components adapt!</p>
</div>
""", unsafe_allow_html=True)
