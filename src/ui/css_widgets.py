"""Widget CSS: UNY Blue floating sidebar, buttons, inputs, tables, and responsive rules."""

WIDGET_CSS = """
[data-testid="stSidebar"] {
    background-color: var(--sidebar-bg);
    border-right: 1px solid var(--border-subtle);
}

[data-testid="stSidebar"] .block-container {
    padding-top: 1.35rem;
    padding-left: 1rem;
    padding-right: 1rem;
}

.sidebar-brand {
    display: flex;
    align-items: center;
    gap: 0.65rem;
    border-bottom: 1px solid var(--border-subtle);
    padding-bottom: 0.85rem;
    margin-bottom: 0.95rem;
}

.sidebar-brand-logo {
    width: 34px;
    height: 34px;
    object-fit: contain;
    flex-shrink: 0;
}

.sidebar-brand-title {
    font-size: 1.22rem;
    font-weight: 700;
    color: var(--ink-primary);
    margin: 0;
    line-height: 1.15;
}

.sidebar-brand-meta {
    font-size: 0.78rem;
    color: var(--ink-secondary);
    margin-top: 0.15rem;
}

.sidebar-status {
    background-color: var(--primary-soft);
    border: 1px solid #D8E7FA;
    border-radius: 12px;
    padding: 0.8rem 0.9rem;
    margin-top: 1rem;
    font-size: 0.82rem;
    line-height: 1.48;
    color: var(--ink-primary);
    overflow-wrap: anywhere;
    word-break: break-word;
}

.sidebar-status-title {
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--primary);
    margin-bottom: 0.4rem;
}

/* Sidebar navigation buttons (no radio circles) */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: var(--ink-primary) !important;
}

[data-testid="stSidebar"] .element-container:has(.stButton) {
    margin-bottom: -0.35rem;
}

[data-testid="stSidebar"] .stButton > button {
    justify-content: flex-start !important;
    text-align: left !important;
    padding: 0.55rem 0.85rem !important;
    min-height: 42px !important;
    border-radius: 10px !important;
    box-shadow: none !important;
}

[data-testid="stSidebar"] .stButton > button > div {
    width: 100%;
    text-align: left !important;
}

[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
    background-color: transparent !important;
    border: 1px solid transparent !important;
    color: var(--ink-primary) !important;
    font-weight: 500 !important;
}

[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
    background-color: var(--primary-soft) !important;
    color: var(--primary) !important;
}

[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background-color: var(--primary) !important;
    border: 1px solid var(--primary) !important;
    box-shadow: 0 3px 8px rgba(0, 45, 114, 0.18) !important;
}

[data-testid="stSidebar"] .stButton > button[kind="primary"] * {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    min-height: 44px !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    cursor: pointer !important;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}

.stButton > button[kind="primary"] {
    background-color: var(--primary) !important;
    border: 1px solid var(--primary) !important;
    color: #FFFFFF !important;
}

.stButton > button[kind="primary"]:hover {
    background-color: var(--primary-hover) !important;
    border-color: var(--primary-hover) !important;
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
    outline: 2px solid var(--primary-hover) !important;
    outline-offset: 2px !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
[data-testid="stFileUploaderDropzone"] {
    border-color: var(--border-subtle) !important;
    border-radius: 10px !important;
    background-color: var(--surface) !important;
}

/* Unified Bento cards for native containers, expanders, charts, dataframes, and tabs */
[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stExpander"] {
    background-color: var(--surface) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 14px !important;
    box-shadow: var(--shadow-card) !important;
}

[data-testid="stPlotlyChart"],
[data-testid="stDataFrame"] {
    background-color: var(--surface) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 14px !important;
    box-shadow: var(--shadow-card) !important;
    overflow: hidden !important;
    padding: 0.35rem !important;
}

button[data-baseweb="tab"] {
    color: var(--ink-secondary) !important;
    font-weight: 600 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--primary) !important;
}

[data-baseweb="tab-highlight"] {
    background-color: var(--primary) !important;
}

[data-testid="stAlert"] {
    border-radius: 12px !important;
    border: 1px solid var(--border-subtle) !important;
    box-shadow: var(--shadow-card) !important;
}

/* HTML tables */
.editorial-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    background-color: var(--surface);
    border: 1px solid var(--border-subtle);
    border-radius: 12px;
    overflow: hidden;
    font-size: 0.9rem;
    margin-bottom: 1rem;
    box-shadow: var(--shadow-card);
}

.editorial-table th {
    background-color: #F4F8FD;
    color: var(--primary);
    font-weight: 700;
    text-align: left;
    padding: 0.65rem 0.9rem;
    border-bottom: 1px solid var(--border-subtle);
}

.editorial-table td {
    padding: 0.6rem 0.9rem;
    border-bottom: 1px solid var(--border-subtle);
    color: var(--ink-primary);
    vertical-align: top;
}

.editorial-table tbody tr:last-child td {
    border-bottom: none;
}

.table-scroll-wrap {
    width: 100%;
    overflow-x: auto;
}

@media (max-width: 960px) {
    .block-container {
        padding: 3.75rem 1.25rem 2.5rem 1.25rem;
    }
    .metric-strip {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
    .card-grid-3,
    .card-grid-2 {
        grid-template-columns: 1fr;
    }
    .topbar-search {
        display: none;
    }
}

@media (max-width: 640px) {
    .block-container {
        padding: 3.5rem 0.9rem 2rem 0.9rem;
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
