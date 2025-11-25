# Streamlit Theme-Aware CSS Components Guide

## Problem Statement

When creating custom CSS components (cards, modals, containers) in Streamlit, hard-coded colors cause visibility issues when users switch between light and dark themes.

**Common Issues:**
- White backgrounds remain white in dark mode → text becomes unreadable
- Black text remains black in light mode → text becomes invisible
- Fixed border colors clash with theme aesthetics
- Custom components look broken in one theme or the other

## Root Cause

Hard-coded CSS color values don't respond to Streamlit's theme changes:

```css
/* ❌ PROBLEM: Hard-coded colors */
.custom-card {
    background-color: white;
    color: black;
    border: 1px solid #cccccc;
}
```

## Solution: Use Streamlit CSS Variables

Streamlit provides CSS variables that automatically update when themes change.

### Core CSS Variables

| Variable | Purpose | Example Value (Light) | Example Value (Dark) |
|----------|---------|----------------------|---------------------|
| `var(--background-color)` | Main background | `#ffffff` | `#0e1117` |
| `var(--secondary-background-color)` | Cards, sidebars | `#f0f2f6` | `#262730` |
| `var(--text-color)` | Primary text | `#31333F` | `#fafafa` |
| `var(--primary-color)` | Accent/brand color | `#ff4b4b` | `#ff4b4b` |

### Implementation

```python
import streamlit as st

st.markdown("""
<style>
/* ✅ SOLUTION: Theme-aware colors */
.custom-card {
    background-color: var(--background-color);
    color: var(--text-color);
    border: 1px solid var(--secondary-background-color);
    border-radius: 10px;
    padding: 20px;
}

.custom-card h3 {
    color: var(--primary-color);
}
</style>

<div class="custom-card">
    <h3>This card adapts automatically!</h3>
    <p>Text and background colors change with the theme.</p>
</div>
""", unsafe_allow_html=True)
```

## Complete Before/After Examples

### Example 1: Basic Card

**Before (Broken):**
```python
st.markdown("""
<style>
.info-box {
    background-color: #ffffff;
    color: #000000;
    border: 2px solid #e0e0e0;
    padding: 15px;
}
</style>
<div class="info-box">
    <h4 style="color: #333333;">Important Info</h4>
    <p>This will be unreadable in dark mode!</p>
</div>
""", unsafe_allow_html=True)
```

**After (Fixed):**
```python
st.markdown("""
<style>
.info-box {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border: 2px solid var(--primary-color);
    padding: 15px;
}
.info-box h4 {
    color: var(--text-color);
}
</style>
<div class="info-box">
    <h4>Important Info</h4>
    <p>This adapts perfectly to any theme!</p>
</div>
""", unsafe_allow_html=True)
```

### Example 2: Modal/Dialog

**Before (Broken):**
```python
st.markdown("""
<style>
.modal {
    background: white;
    color: black;
    border: 1px solid gray;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)
```

**After (Fixed):**
```python
st.markdown("""
<style>
.modal {
    background: var(--background-color);
    color: var(--text-color);
    border: 1px solid var(--secondary-background-color);
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)
```

### Example 3: Stats Card with Gradient

```python
st.markdown("""
<style>
.stats-card {
    background: linear-gradient(
        135deg,
        var(--secondary-background-color) 0%,
        var(--background-color) 100%
    );
    color: var(--text-color);
    border: 1px solid var(--primary-color);
    border-radius: 10px;
    padding: 20px;
    text-align: center;
}

.stats-number {
    font-size: 48px;
    font-weight: bold;
    color: var(--primary-color);
}

.stats-label {
    color: var(--text-color);
    font-size: 14px;
    opacity: 0.8;
}
</style>

<div class="stats-card">
    <div class="stats-number">1,234</div>
    <div class="stats-label">Total Users</div>
</div>
""", unsafe_allow_html=True)
```

## Best Practices

### ✅ DO:

1. **Always use CSS variables for colors**
   ```css
   color: var(--text-color);
   background-color: var(--background-color);
   ```

2. **Use semantic variable names**
   - Use `--background-color` for main backgrounds
   - Use `--secondary-background-color` for nested elements
   - Use `--primary-color` for accents and CTAs

3. **Keep shadows subtle**
   ```css
   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
   /* Works in both themes because it's semi-transparent */
   ```

4. **Test both themes**
   - Always test your custom components in both light and dark mode
   - Settings → Theme to toggle

### ❌ DON'T:

1. **Don't hard-code colors**
   ```css
   /* ❌ BAD */
   background-color: white;
   color: black;
   ```

2. **Don't use opacity on backgrounds if text is over them**
   ```css
   /* ❌ BAD - Can cause readability issues */
   background-color: rgba(255, 255, 255, 0.5);
   ```

3. **Don't assume theme**
   ```python
   # ❌ BAD - Assumes light theme
   if theme == "light":
       color = "black"
   ```

## Advanced Patterns

### Pattern 1: Hover Effects

```python
st.markdown("""
<style>
.interactive-card {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border: 2px solid transparent;
    transition: all 0.3s ease;
}

.interactive-card:hover {
    border-color: var(--primary-color);
    transform: translateY(-5px);
    box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
}
</style>
""", unsafe_allow_html=True)
```

### Pattern 2: Alert Components

```python
st.markdown("""
<style>
.alert {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    padding: 15px;
    border-radius: 5px;
    margin: 10px 0;
}

.alert-success {
    border-left: 4px solid #28a745;
}

.alert-warning {
    border-left: 4px solid #ffc107;
}

.alert-danger {
    border-left: 4px solid #dc3545;
}

.alert-info {
    border-left: 4px solid #17a2b8;
}
</style>

<div class="alert alert-success">✅ Success message</div>
<div class="alert alert-warning">⚠️ Warning message</div>
<div class="alert alert-danger">❌ Error message</div>
<div class="alert alert-info">ℹ️ Info message</div>
""", unsafe_allow_html=True)
```

### Pattern 3: Badge/Tag Components

```python
st.markdown("""
<style>
.badge {
    display: inline-block;
    background-color: var(--primary-color);
    color: white;
    padding: 4px 12px;
    border-radius: 12px;
    font-size: 12px;
    font-weight: bold;
    margin: 2px;
}

.badge-outline {
    background-color: transparent;
    color: var(--primary-color);
    border: 1px solid var(--primary-color);
}

.badge-secondary {
    background-color: var(--secondary-background-color);
    color: var(--text-color);
    border: 1px solid var(--text-color);
}
</style>

<span class="badge">New</span>
<span class="badge-outline">Featured</span>
<span class="badge-secondary">Beta</span>
""", unsafe_allow_html=True)
```

## Testing Checklist

- [ ] Component is readable in light mode
- [ ] Component is readable in dark mode
- [ ] Text has sufficient contrast in both themes
- [ ] Borders are visible in both themes
- [ ] Hover states work in both themes
- [ ] No hard-coded color values in CSS
- [ ] Shadows are subtle and work in both themes

## Common Pitfalls

### Pitfall 1: Mixing Hard-coded and Variable Colors

```css
/* ❌ BAD - Inconsistent */
.mixed-card {
    background-color: var(--background-color); /* Theme-aware */
    color: black; /* Hard-coded - breaks in dark mode */
}

/* ✅ GOOD - Consistent */
.good-card {
    background-color: var(--background-color);
    color: var(--text-color);
}
```

### Pitfall 2: Forgetting Nested Elements

```css
/* ❌ BAD - h3 color is hard-coded */
.card {
    background-color: var(--background-color);
    color: var(--text-color);
}
.card h3 {
    color: #333333; /* Breaks in dark mode */
}

/* ✅ GOOD - All colors use variables */
.card {
    background-color: var(--background-color);
    color: var(--text-color);
}
.card h3 {
    color: var(--primary-color);
}
```

### Pitfall 3: Image Backgrounds

```css
/* ⚠️ CAUTION - May need adjustments */
.image-card {
    background-image: url('image.jpg');
    color: white; /* May be unreadable on some images */
}

/* ✅ BETTER - Add overlay */
.image-card {
    background-image: linear-gradient(
        rgba(0, 0, 0, 0.5),
        rgba(0, 0, 0, 0.5)
    ), url('image.jpg');
    color: white;
}
```

## Quick Reference

### Complete Variable List

```css
/* Layout & Background */
var(--background-color)           /* Main app background */
var(--secondary-background-color) /* Sidebar, cards, containers */

/* Text */
var(--text-color)                 /* Primary text color */

/* Interactive Elements */
var(--primary-color)              /* Buttons, links, accents */

/* Borders & Dividers */
/* Use secondary-background-color or primary-color for borders */
```

## Troubleshooting

### Issue: Component still doesn't change with theme

**Solution:** Verify you're not using `!important` with hard-coded colors

```css
/* ❌ BAD */
color: black !important;

/* ✅ GOOD */
color: var(--text-color) !important;
```

### Issue: Colors look washed out

**Solution:** Layer backgrounds for depth

```css
/* Layer primary and secondary backgrounds */
.container {
    background-color: var(--background-color);
}

.card {
    background-color: var(--secondary-background-color);
}
```

### Issue: Need more color variety

**Solution:** Combine variables with opacity

```css
.subtle-card {
    background-color: var(--secondary-background-color);
    border: 1px solid var(--primary-color);
    border-opacity: 0.5;
}
```

## Additional Resources

- Test your component: Settings → Theme → Toggle between Light/Dark
- Streamlit theme documentation: https://docs.streamlit.io/
- CSS color contrast checker: https://webaim.org/resources/contrastchecker/

## Summary

**The golden rule:** Never hard-code colors in custom Streamlit CSS. Always use Streamlit's CSS variables (`var(--background-color)`, `var(--text-color)`, etc.) to ensure your components adapt automatically to theme changes.
