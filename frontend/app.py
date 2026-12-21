"""Qever AI frontend, written in Python with Streamlit.

Run: python -m streamlit run app.py   (the backend must be running on port 8000)

Streamlit runs this file from top to bottom after every click. Values that must
survive between two runs are kept in st.session_state.
"""
import datetime as dt
import re

import altair as alt
import pandas as pd
import streamlit as st

import api_client as api

PAGES = ["Panel", "Yükle", "Galeri", "İstatistik"]
QUALITY = {"good": "İyi", "medium": "Orta", "bad": "Kötü"}
QUALITY_ICONS = {"good": "🟢", "medium": "🟠", "bad": "🔴"}
QUALITY_COLORS = ["#22a06b", "#d9911a", "#d64545"]
CORAL = "#ef6a4c"
SORTS = {"newest": "En yeni", "score_desc": "Puan: yüksekten düşüğe", "score_asc": "Puan: düşükten yükseğe"}
MONTHS = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz",
          "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
UPLOAD_ERRORS = {
    "Unsupported format": "Desteklenmeyen format",
    "File too large": "Dosya çok büyük",
    "Image too large": "Resim çok büyük",
    "Unreadable image": "Resim okunamadı",
    "Upload failed": "Yükleme başarısız",
}
PAGE_SIZE = 24  # photos shown in the gallery before "Daha fazla"


# --- Small helpers ---
def plain(text: str) -> str:
    """Show user text as it is: escape the characters Markdown would change."""
    return
