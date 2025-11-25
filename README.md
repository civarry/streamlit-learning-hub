# 🚀 Streamlit Learning Hub

A comprehensive, interactive learning resource for Streamlit development with best practices, theme-aware components, and live demonstrations.

## 📚 What's Included

### 🏠 Home Page
Landing page with navigation to all resources and learning paths.

### 📖 Reference Guide
One-page comprehensive reference with:
- ✅ DO vs ❌ DON'T comparisons
- Live broken/working visual examples
- Copy-paste ready code snippets
- 10 comprehensive sections covering:
  - Theme-Aware CSS
  - Caching & Performance
  - Session State
  - Fragments (Partial Reruns)
  - Modern Widgets (v1.37.0+)
  - Data Components
  - Layout Patterns
  - Forms & Validation
  - File Upload
  - Best Practices Summary

**🎨 Interactive Feature:** Toggle between light/dark themes to see what breaks and what works!

### 🎨 Comprehensive Demo
Multi-section interactive demo with:
- 8 navigable sections
- Live auto-refreshing fragments
- Real-time data editing
- File upload demonstrations
- Interactive component playground
- Modern Streamlit widgets

### 📄 Documentation Files
- **THEME_AWARE_CSS_GUIDE.md** - Complete guide to creating theme-aware components
- **STREAMLIT_BEST_PRACTICES.md** - Production-ready patterns and best practices

## 🎯 Key Features

✅ **Theme-Aware Components** - All custom CSS uses variables that adapt to light/dark mode
✅ **Live Visual Comparisons** - See what breaks vs what works in real-time
✅ **Latest Streamlit Features** - Built with Streamlit 1.37.0+ features
✅ **Production-Ready Code** - All examples are copy-paste ready
✅ **Performance Optimized** - Demonstrates caching, fragments, and best practices
✅ **Comprehensive Coverage** - From basics to advanced patterns

## 🚀 Quick Start

### Local Development

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd stTest
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app:**
   ```bash
   streamlit run Home.py
   ```

4. **Open your browser:**
   Navigate to `http://localhost:8501`

5. **Try toggling themes:**
   - Click Settings (⋮) → Theme
   - Switch between Light and Dark
   - Watch the visual comparisons!

## ☁️ Deploy to Streamlit Community Cloud

### Prerequisites
- GitHub account
- Streamlit Community Cloud account (free at [share.streamlit.io](https://share.streamlit.io))

### Deployment Steps

1. **Create GitHub Repository:**
   ```bash
   # On GitHub.com, create a new repository (don't initialize with README)
   # Then push your code:

   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git add .
   git commit -m "Initial commit: Streamlit Learning Hub"
   git push -u origin main
   ```

2. **Deploy on Streamlit Community Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Click "New app"
   - Select your repository
   - Set **Main file path:** `Home.py`
   - Click "Deploy"

3. **Your app will be live at:**
   `https://YOUR_USERNAME-YOUR_REPO_NAME.streamlit.app`

### Environment Variables (if needed)
If you add any secrets later:
1. Go to your app settings on Streamlit Community Cloud
2. Click "Secrets"
3. Add your secrets in TOML format

## 📁 Project Structure

```
stTest/
├── Home.py                           # Landing page (main entry point)
├── pages/
│   ├── 1_📖_Reference_Guide.py       # Comprehensive reference
│   └── 2_🎨_Comprehensive_Demo.py    # Interactive demo
├── THEME_AWARE_CSS_GUIDE.md          # CSS theming documentation
├── STREAMLIT_BEST_PRACTICES.md       # Best practices guide
├── requirements.txt                   # Python dependencies
├── .streamlit/
│   └── config.toml                   # Streamlit configuration
├── .gitignore                        # Git ignore rules
└── README.md                         # This file
```

## 🎨 Theme-Aware CSS

This project demonstrates how to create custom Streamlit components that adapt to light/dark themes:

```python
st.markdown("""
<style>
.my-card {
    background-color: var(--background-color);
    color: var(--text-color);
    border: 2px solid var(--primary-color);
}
</style>
""", unsafe_allow_html=True)
```

**Available CSS Variables:**
- `var(--background-color)` - Main background
- `var(--secondary-background-color)` - Cards, sidebars
- `var(--text-color)` - Primary text
- `var(--primary-color)` - Accent color

## 💡 Best Practices Demonstrated

### Caching
```python
@st.cache_data
def load_data(file):
    return pd.read_csv(file)

@st.cache_resource
def load_model():
    return load_ml_model()
```

### Session State
```python
if 'counter' not in st.session_state:
    st.session_state.counter = 0

if st.button("Increment"):
    st.session_state.counter += 1
```

### Fragments
```python
@st.fragment(run_every="5s")
def live_metrics():
    st.metric("Users", get_user_count())
```

## 📦 Dependencies

- **streamlit** >= 1.37.0 - Web framework
- **pandas** >= 2.0.0 - Data manipulation
- **numpy** >= 1.24.0 - Numerical computing

## 🤝 Contributing

Feel free to:
- Report bugs
- Suggest new examples
- Improve documentation
- Add new patterns

## 📝 License

This is a learning resource. Feel free to use, modify, and share!

## 🔗 Resources

- [Streamlit Documentation](https://docs.streamlit.io/)
- [Streamlit Community Cloud](https://share.streamlit.io/)
- [Streamlit Gallery](https://streamlit.io/gallery)
- [Streamlit Forums](https://discuss.streamlit.io/)

## 💡 Tips

1. **First Time?** Start with the Reference Guide
2. **Toggle Your Theme** to see visual comparisons
3. **Copy Code Examples** - All snippets are production-ready
4. **Check the Docs** - Read the markdown files for deep dives

## 📞 Support

If you find this helpful, consider:
- ⭐ Starring the repository
- 🐛 Reporting issues
- 📖 Improving documentation
- 🔄 Sharing with others

---

**Built with Streamlit 1.37.0+ | All components are theme-aware**

💡 *Toggle between light and dark mode to see all custom components adapt automatically!*
