"""Widget CSS: sidebar, buttons, form inputs, tables, and responsive rules."""

WIDGET_CSS = """
[data-testid="stSidebar"] {
    background-color: var(--sidebar-bg);
    border-right: 1px solid var(--border-subtle);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 1.5rem;
    padding-left: 1.1rem;
    padding-right: 1.1rem;
}

.sidebar-brand {
    border-bottom: 2px solid var(--primary);
    padding-bottom: 0.75rem;
    margin-bottom: 1rem;
}

.sidebar-brand-title {
    font-family: "Newsreader", Georgia, serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin: 0;
    line-height: 1.15;
}

.sidebar-brand-meta {
    font-size: 0.82rem;
    color: var(--ink-secondary);
    margin-top: 0.2rem;
}

.sidebar-status {
    background-color: var(--surface);
    border: 1px solid var(--border-subtle);
    border-radius: 6px;
    padding: 0.75rem 0.85rem;
    margin-top: 1rem;
    font-size: 0.84rem;
    line-height: 1.45;
    color: var(--ink-primary);
}

.sidebar-status-title {
    font-size: 0.76rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--primary);
    margin-bottom: 0.4rem;
}

/* Sidebar radio navigation */
[data-testid="stSidebar"] div[role="radiogroup"] > label {
    background-color: transparent;
    border: 1px solid transparent;
    border-radius: 6px;
    padding: 0.55rem 0.75rem;
    margin-bottom: 0.25rem;
    min-height: 44px;
    display: flex;
    align-items: center;
    cursor: pointer;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {
    background-color: rgba(18, 69, 89, 0.08);
    border-color: var(--border-subtle);
}

[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
    background-color: var(--primary-soft);
    border-color: var(--primary);
    border-left: 4px solid var(--primary);
    font-weight: 600;
}

[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #1A1D21 !important;
    font-weight: 500 !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #1A1D21 !important;
}

[data-testid="stSidebar"] div[role="radiogroup"] [data-checked="true"] p {
    color: #124559 !important;
    font-weight: 700 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    min-height: 44px !important;
    border-radius: 6px !important;
    font-weight: 600 !important;
    cursor: pointer !important;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}

.stButton > button[kind="primary"] {
    background-color: var(--accent) !important;
    border: 1px solid var(--accent) !important;
    color: #FFFFFF !important;
}

.stButton > button[kind="primary"]:hover {
    background-color: var(--accent-hover) !important;
    border-color: var(--accent-hover) !important;
}

.stButton > button[kind="secondary"],
.stDownloadButton > button {
    background-color: var(--surface) !important;
    border: 1px solid var(--primary) !important;
    color: var(--primary) !important;
}

.stButton > button[kind="secondary"]:hover,
.stDownloadButton > button:hover {
    background-color: var(--primary-soft) !important;
}

.stButton > button:disabled,
.stDownloadButton > button:disabled {
    cursor: not-allowed !important;
    opacity: 0.55 !important;
}

a[href], summary, select, input[type="checkbox"], input[type="radio"] {
    cursor: pointer;
}

*:focus-visible {
    outline: 2px solid var(--accent) !important;
    outline-offset: 2px !important;
}

/* Form input borders >= 3:1 against white/paper background */
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
[data-testid="stFileUploaderDropzone"] {
    border-color: var(--border-strong) !important;
    border-radius: 6px !important;
}

/* HTML tables */
.editorial-table {
    width: 100%;
    border-collapse: collapse;
    background-color: var(--surface);
    border: 1px solid var(--border-subtle);
    font-size: 0.92rem;
    margin-bottom: 1rem;
}

.editorial-table th {
    background-color: var(--primary-soft);
    color: var(--ink-primary);
    font-weight: 700;
    text-align: left;
    padding: 0.65rem 0.85rem;
    border-bottom: 2px solid var(--primary);
}

.editorial-table td {
    padding: 0.6rem 0.85rem;
    border-bottom: 1px solid var(--border-subtle);
    color: var(--ink-primary);
    vertical-align: top;
}

.table-scroll-wrap {
    width: 100%;
    overflow-x: auto;
}

@media (max-width: 960px) {
    .block-container {
        padding-left: 1.25rem;
        padding-right: 1.25rem;
        padding-top: 1.35rem;
    }
    .metric-strip {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

@media (max-width: 640px) {
    .block-container {
        padding-left: 0.9rem;
        padding-right: 0.9rem;
        padding-top: 1rem;
    }
    .metric-strip {
        grid-template-columns: 1fr;
    }
    .paper-card {
        padding: 0.95rem 1rem;
    }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        transition: none !important;
        animation: none !important;
    }
}
"""
