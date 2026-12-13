"""Streamlit view modules for StatML Studio."""

from src.views.home import render_home_page
from src.views.options import PAGES
from src.views.results import render_results_page
from src.views.supervised import render_supervised_page
from src.views.unsupervised import render_unsupervised_page
from src.views.upload import render_upload_page

__all__ = [
    "PAGES",
    "render_home_page",
    "render_results_page",
    "render_supervised_page",
    "render_unsupervised_page",
    "render_upload_page",
]
