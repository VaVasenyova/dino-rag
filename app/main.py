"""
DinoRAG — Streamlit UI

Запуск:
    uv run streamlit run app/main.py
    # или
    streamlit run app/main.py
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import streamlit as st
from app.generator import generate_answer

# ── Конфиг страницы ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="🦕 DinoRAG",
    page_icon="🦕",
    layout="wide",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=IBM+Plex+Mono:wght@400;600&display=swap');

    .dino-header {
        font-family: 'Bebas Neue', cursive;
        font-size: 3.5rem;
        letter-spacing: 0.08em;
        color: #e8d5a3;
        text-shadow: 3px 3px 0px #5c3d1e;
        margin-bottom: 0;
    }
    .dino-sub {
        font-family: 'IBM Plex Mono', monospace;
        color: #a0856a;
        font-size: 0.85rem;
        margin-top: 0;
        letter-spacing: 0.12em;
    }
    .source-card {
        background: #1a1210;
        border: 1px solid #5c3d1e;
        border-left: 4px solid #c87941;
        border-radius: 6px;
        padding: 0.9rem 1.2rem;
        margin: 0.5rem 0;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 0.82rem;
        color: #d4b896;
    }
    .source-title {
        font-size: 1.05rem;
        font-weight: 600;
        color: #f0c070;
    }
    .score-badge {
        background: #3d1f0a;
        border: 1px solid #c87941;
        color: #f0a050;
        padding: 2px 8px;
        border-radius: 12px;
        font-size: 0.75rem;
        font-family: 'IBM Plex Mono', monospace;
    }
    .refused-box {
        background: #1a1010;
        border: 1px solid #7a3030;
        border-left: 4px solid #c03030;
        border-radius: 6px;
        padding: 1rem 1.2rem;
        color: #d07070;
        font-family: 'IBM Plex Mono', monospace;
    }
    .demo-btn {
        font-size: 0.8rem;
    }
    .stat-box {
        background: #120e0a;
        border: 1px solid #3d2810;
        border-radius: 8px;
        padding: 0.7rem 1rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🦴 DinoRAG")
    st.markdown("*База знаний о динозаврах*")
    st.divider()

    st.markdown("**📋 Demo-вопросы:**")

    DEMO_QUERIES = [
        "What did T. rex eat?",
        "Dinosaurs that lived in Argentina",
        "Largest feathered dinosaur",
        "Armored dinosaur with tail club",
        "Herbivore with long neck sauropod",
        "Small dinosaur feathers China",
    ]

    for dq in DEMO_QUERIES:
        if st.button(f"🔍 {dq}", key=dq, use_container_width=True):
            st.session_state["query"] = dq

    st.divider()

    st.markdown("**❌ Negative-тест:**")
    NEG_QUERIES = [
        "How to cook pasta",
        "Bitcoin price 2024",
    ]
    for nq in NEG_QUERIES:
        if st.button(f"🚫 {nq}", key=nq, use_container_width=True):
            st.session_state["query"] = nq

    st.divider()
    st.markdown("""
    **ℹ️ Как работает RAG:**
    1. Вопрос → TF-IDF вектор
    2. Cosine similarity по индексу
    3. Top-K чанков → ответ
    """)
    st.markdown("**📦 Данные:** Dinosaur Genera Dataset")
    st.markdown("**🔧 Индекс:** TF-IDF + bigrams")

# ── Main UI ───────────────────────────────────────────────────────────────────
st.markdown('<p class="dino-header">🦕 DinoRAG</p>', unsafe_allow_html=True)
st.markdown('<p class="dino-sub">RAG-система по базе данных динозавров | TF-IDF + Cosine Similarity</p>',
            unsafe_allow_html=True)

st.divider()

# Поле ввода
query = st.text_input(
    "Введите вопрос о динозаврах:",
    value=st.session_state.get("query", ""),
    placeholder="Например: Which dinosaurs had feathers?",
    key="query_input",
)

col1, col2 = st.columns([1, 5])
with col1:
    search_clicked = st.button("🔍 Найти", type="primary", use_container_width=True)

# ── Обработка запроса ─────────────────────────────────────────────────────────
active_query = st.session_state.get("query", "") or query

if active_query and (search_clicked or st.session_state.get("query")):
    # Сбрасываем триггер sidebar-кнопок
    if "query" in st.session_state:
        del st.session_state["query"]

    with st.spinner("🦴 Ищу в базе динозавров..."):
        result = generate_answer(active_query)

    st.divider()

    if result["refused"]:
        st.markdown(
            f'<div class="refused-box">🚫 <strong>Данные не найдены</strong><br><br>{result["answer"]}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(f"### 📖 Результаты по запросу: *{active_query}*")

        # Метрики
        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric("Найдено источников", len(result["sources"]))
        with m2:
            best_score = result["sources"][0]["score"] if result["sources"] else 0
            st.metric("Лучший score", f"{best_score:.3f}")
        with m3:
            st.metric("Тип индекса", "TF-IDF")

        st.divider()

        # Источники
        st.markdown("#### 🦴 Источники")
        for i, src in enumerate(result["sources"], 1):
            score_pct = int(src["score"] * 100)
            st.markdown(f"""
            <div class="source-card">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px">
                    <span class="source-title">#{i} {src['title']}</span>
                    <span class="score-badge">score: {src['score']:.4f} | {score_pct}%</span>
                </div>
                <div style="color:#a0856a; font-size:0.75rem; margin-bottom:6px">
                    doc_id: {src['doc_id']} &nbsp;|&nbsp;
                    🍽 {src.get('diet','?')} &nbsp;|&nbsp;
                    🕰 {src.get('period','?')} &nbsp;|&nbsp;
                    📍 {src.get('lived_in','?')}
                </div>
                <div>{src['text']}</div>
            </div>
            """, unsafe_allow_html=True)

        # Score visualization
        st.divider()
        st.markdown("#### 📊 Релевантность источников")
        import pandas as pd
        chart_data = pd.DataFrame({
            "Динозавр": [s["title"] for s in result["sources"]],
            "Score": [s["score"] for s in result["sources"]],
        })
        st.bar_chart(chart_data.set_index("Динозавр"))

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.markdown(
    '<div style="text-align:center; color:#5a3d25; font-family:\'IBM Plex Mono\', monospace; '
    'font-size:0.75rem">DinoRAG · Dinosaur Genera Dataset · TF-IDF pipeline</div>',
    unsafe_allow_html=True,
)
