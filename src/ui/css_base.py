"""Base CSS: fonts, color variables, layout, typography, cards, and metrics."""

BASE_CSS = """
@import url("https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Newsreader:opsz,wght@6..72,500;6..72,600;6..72,700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap");

:root {
    --bg-paper: #F7F5F0;
    --surface: #FFFFFF;
    --sidebar-bg: #EFECE4;
    --border-subtle: #C9CFD8;
    --border-strong: #64707D;
    --ink-primary: #1A1D21;
    --ink-secondary: #4A515B;
    --primary: #124559;
    --primary-soft: #E6F0F4;
    --accent: #B54708;
    --accent-hover: #9A3412;
}

html, body, .stApp {
    background-color: var(--bg-paper);
    color: var(--ink-primary);
    font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    overflow-x: hidden;
}

[data-testid="stAppViewContainer"] {
    background-color: var(--bg-paper);
    overflow-x: hidden;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

h1, h2, .editorial-h1, .editorial-h2 {
    font-family: "Newsreader", Georgia, serif;
    color: var(--ink-primary);
    letter-spacing: -0.015em;
}

h3, h4, p, li, label, span, div {
    font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

code, pre, .mono-val {
    font-family: "IBM Plex Mono", Consolas, monospace;
    font-variant-numeric: tabular-nums;
}

.page-header {
    border-top: 2px solid var(--primary);
    padding-top: 1rem;
    margin-bottom: 1.5rem;
}

.page-index {
    font-family: "IBM Plex Mono", Consolas, monospace;
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--primary);
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 0.35rem;
}

.page-title {
    font-family: "Newsreader", Georgia, serif;
    font-size: clamp(1.65rem, 2.6vw, 2.35rem);
    font-weight: 600;
    line-height: 1.18;
    color: var(--ink-primary);
    margin: 0 0 0.45rem 0;
}

.page-subtitle {
    font-size: 1rem;
    line-height: 1.55;
    color: var(--ink-secondary);
    max-width: 72ch;
    margin: 0;
}

.section-rule {
    border-top: 2px solid var(--primary);
    padding-top: 0.75rem;
    margin-top: 1.5rem;
    margin-bottom: 0.9rem;
}

.section-title {
    font-family: "Newsreader", Georgia, serif;
    font-size: clamp(1.2rem, 1.8vw, 1.5rem);
    font-weight: 600;
    color: var(--ink-primary);
    margin: 0;
}

.paper-card {
    background-color: var(--surface);
    border: 1px solid var(--border-subtle);
    border-radius: 6px;
    padding: 1.15rem 1.25rem;
    margin-bottom: 1rem;
}

.paper-card h4 {
    font-size: 1rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin: 0 0 0.4rem 0;
}

.paper-card p {
    font-size: 0.93rem;
    line-height: 1.55;
    color: var(--ink-secondary);
    margin: 0;
}

.metric-strip {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 0.85rem;
    margin-bottom: 1.25rem;
}

.metric-box {
    background-color: var(--surface);
    border: 1px solid var(--border-subtle);
    border-top: 2px solid var(--primary);
    border-radius: 6px;
    padding: 0.85rem 1rem;
}

.metric-label {
    font-size: 0.78rem;
    font-weight: 600;
    color: var(--ink-secondary);
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-bottom: 0.3rem;
}

.metric-value {
    font-family: "IBM Plex Mono", Consolas, monospace;
    font-variant-numeric: tabular-nums;
    font-size: 1.38rem;
    font-weight: 600;
    color: var(--ink-primary);
    line-height: 1.2;
}

.metric-note {
    font-size: 0.8rem;
    color: var(--ink-secondary);
    margin-top: 0.25rem;
}

.empty-state-box {
    background-color: var(--surface);
    border: 1px solid var(--border-subtle);
    border-radius: 6px;
    padding: 1.25rem 1.35rem;
    margin: 1rem 0 1.25rem 0;
}

.empty-state-title {
    font-family: "Newsreader", Georgia, serif;
    font-size: 1.25rem;
    font-weight: 600;
    color: var(--ink-primary);
    margin: 0 0 0.35rem 0;
}

.empty-state-body {
    font-size: 0.95rem;
    color: var(--ink-secondary);
    line-height: 1.55;
    margin: 0;
}
"""
