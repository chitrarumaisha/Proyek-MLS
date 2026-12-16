"""Base CSS: UNY Blue Bento variables, layout, typography, cards, and KPI strip."""

BASE_CSS = """
@import url("https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap");
@import url("https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css");

:root {
    --bg-paper: #EEF3FA;
    --surface: #FFFFFF;
    --sidebar-bg: #FFFFFF;
    --border-subtle: #DDE6F2;
    --border-strong: #94A3B8;
    --ink-primary: #0F172A;
    --ink-secondary: #475569;
    --primary: #002D72;
    --primary-hover: #0B4F9C;
    --primary-soft: #EAF2FC;
    --accent: #002D72;
    --accent-hover: #0B4F9C;
    --gold: #D4A017;
    --shadow-card: 0 2px 10px rgba(0, 45, 114, 0.05);
}

html, body, .stApp, [data-testid="stAppViewContainer"] {
    background-color: var(--bg-paper);
    color: var(--ink-primary);
    font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    overflow-x: hidden;
}

.block-container {
    max-width: 1220px;
    padding: 4.25rem 2rem 3rem 2rem;
}

[data-testid="stHeader"] {
    background-color: var(--bg-paper);
}

h1, h2, h3, h4, h5, p, li, label, span, div {
    font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

h4, h5 {
    font-size: 1rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin: 0.15rem 0 0.55rem 0;
}

code, pre, .mono-val {
    font-family: "IBM Plex Mono", Consolas, monospace;
    font-variant-numeric: tabular-nums;
}

.topbar-bento {
    background-color: var(--surface);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 0.6rem 1.05rem;
    margin-bottom: 1.15rem;
    box-shadow: var(--shadow-card);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
}

.topbar-search {
    background-color: #F4F8FD;
    border: 1px solid var(--border-subtle);
    border-radius: 10px;
    padding: 0.42rem 0.85rem;
    font-size: 0.86rem;
    color: var(--ink-secondary);
    flex: 1;
    max-width: 420px;
}

.topbar-profile {
    display: flex;
    align-items: center;
    gap: 0.55rem;
    font-size: 0.86rem;
    font-weight: 600;
    color: var(--ink-primary);
    white-space: nowrap;
}

.topbar-avatar {
    width: 32px;
    height: 32px;
    border-radius: 999px;
    background-color: var(--primary);
    color: #FFFFFF;
    font-size: 0.78rem;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}

.page-header {
    margin-bottom: 1.15rem;
}

.page-index {
    display: inline-block;
    background-color: var(--primary-soft);
    color: var(--primary);
    font-family: "IBM Plex Mono", Consolas, monospace;
    font-size: 0.76rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 0.24rem 0.65rem;
    border-radius: 999px;
    margin-bottom: 0.45rem;
}

.page-title {
    font-size: clamp(1.45rem, 2.3vw, 2rem);
    font-weight: 700;
    line-height: 1.2;
    color: var(--ink-primary);
    letter-spacing: -0.02em;
    margin: 0 0 0.35rem 0;
}

.page-subtitle {
    font-size: 0.96rem;
    line-height: 1.5;
    color: var(--ink-secondary);
    max-width: 74ch;
    margin: 0;
}

.section-rule {
    padding-top: 0.25rem;
    margin-top: 1.35rem;
    margin-bottom: 0.75rem;
}

.section-title {
    font-size: clamp(1.1rem, 1.6vw, 1.35rem);
    font-weight: 700;
    color: var(--ink-primary);
    margin: 0;
    overflow-wrap: anywhere;
}

.paper-card,
.empty-state-box {
    background-color: var(--surface);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 1.15rem 1.25rem;
    margin-bottom: 1rem;
    box-shadow: var(--shadow-card);
}

.bento-subcard {
    background-color: #F4F8FD;
    border: 1px solid var(--border-subtle);
    border-radius: 12px;
    padding: 1rem 1.1rem;
    margin-bottom: 0.75rem;
}

.paper-card h4,
.bento-subcard h4 {
    font-size: 0.98rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin: 0 0 0.35rem 0;
}

.paper-card p,
.bento-subcard p {
    font-size: 0.9rem;
    line-height: 1.5;
    color: var(--ink-secondary);
    margin: 0;
}

.metric-strip {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 0.9rem;
    margin-bottom: 1.2rem;
}

.metric-box {
    background-color: var(--surface);
    border: 1px solid var(--border-subtle);
    border-radius: 14px;
    padding: 0.95rem 1.1rem;
    box-shadow: var(--shadow-card);
}

.metric-label {
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--ink-secondary);
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin-bottom: 0.3rem;
}

.bi {
    vertical-align: -0.08em;
}

.icon-lead {
    color: var(--primary);
    margin-right: 0.4rem;
}

.metric-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.35rem;
}

.metric-icon {
    width: 28px;
    height: 28px;
    border-radius: 8px;
    background-color: var(--primary-soft);
    color: var(--primary);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 0.92rem;
    flex-shrink: 0;
}

.metric-value {
    font-family: "IBM Plex Mono", Consolas, monospace;
    font-variant-numeric: tabular-nums;
    font-size: 1.38rem;
    font-weight: 700;
    color: var(--ink-primary);
    line-height: 1.2;
}

.metric-note {
    font-size: 0.79rem;
    color: var(--ink-secondary);
    margin-top: 0.28rem;
}

.empty-state-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin: 0 0 0.35rem 0;
}

.empty-state-body {
    font-size: 0.94rem;
    color: var(--ink-secondary);
    line-height: 1.55;
    margin: 0;
}

.card-grid-2 {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.85rem;
    margin-bottom: 0.85rem;
    align-items: stretch;
}

.card-grid-3 {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1rem;
    margin-bottom: 1rem;
    align-items: stretch;
}

.card-grid-2 > *,
.card-grid-3 > * {
    height: 100%;
    margin-bottom: 0;
    display: flex;
    flex-direction: column;
}

.status-banner {
    display: flex;
    align-items: flex-start;
    gap: 0.65rem;
    background-color: var(--surface);
    border-radius: 12px;
    padding: 0.8rem 1rem;
    margin: 0.6rem 0 1rem 0;
    font-size: 0.9rem;
    line-height: 1.5;
    font-weight: 500;
    color: var(--ink-primary);
    box-shadow: var(--shadow-card);
}

.status-icon {
    font-size: 1rem;
    line-height: 1.4;
    flex-shrink: 0;
}

.status-success { border: 1px solid #B7E4DA; }
.status-success .status-icon { color: #0F766E; }

.status-info { border: 1px solid #C8DCF5; }
.status-info .status-icon { color: #002D72; }

.status-warning { border: 1px solid #F3D999; }
.status-warning .status-icon { color: #B45309; }

.status-error { border: 1px solid #F5C2C7; }
.status-error .status-icon { color: #B91C1C; }
"""
