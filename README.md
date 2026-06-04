# 🦕 DinoRAG

RAG-система по базе данных динозавров.  
Pipeline: данные → чанки → TF-IDF индекс → поиск → ответ.

**Данные:** [Dinosaur Genera Dataset](https://www.kaggle.com/datasets/canozensoy/dinosaur-genera-dataset) (Kaggle)  
**Документы:** [doc/DATA.md](doc/DATA.md) · **Улучшения:** [IMPROVEMENTS.md](IMPROVEMENTS.md)

## Быстрый старт

```bash
# 1. Зависимости
uv sync

# 2. Сборка индекса
uv run python scripts/build_index.py

# 3. UI
uv run streamlit run app/main.py
```

Открыть: http://localhost:8501

## Структура проекта

```
dino-rag/
├── app/
│   ├── config.py       # пути, TOP_K, CHUNK_SIZE
│   ├── chunker.py      # нарезка текста с overlap
│   ├── retriever.py    # TF-IDF + cosine top-k
│   ├── generator.py    # сборка ответа из чанков
│   ├── prompts.py      # порог отказа, шаблоны
│   └── main.py         # Streamlit UI
├── scripts/
│   ├── generate_dataset.py   # генерация datasets.json
│   ├── ingest.py             # нормализация документов
│   ├── build_index.py        # ingest + chunk + TF-IDF
│   ├── check_retrieval.py    # проверка retriever
│   └── check_generator.py   # проверка generator
├── data/
│   ├── raw/datasets.json     # исходные данные (97 динозавров)
│   ├── processed/            # documents.jsonl, chunks.jsonl
│   └── index/                # vectorizer.pkl, matrix.npz
├── tests/
│   ├── test_chunker.py       # 6 тестов
│   ├── test_retriever.py     # 7 тестов
│   └── test_generator.py     # 5 тестов
├── doc/
│   └── DATA.md
├── homework/
│   └── SUBMISSION.md
└── IMPROVEMENTS.md
```

## Demo-вопросы

| Вопрос | Ожидание |
|--------|----------|
| `What did T. rex eat?` | Tyrannosauridae, score > 0.15 |
| `Dinosaurs that lived in Argentina` | Eoraptor, Carnotaurus, score > 0.15 |
| `Armored dinosaur with tail club` | Ankylosaurus, score > 0.30 |
| `How to cook pasta` | ❌ отказ (score < 0.15) |

## Проверка из консоли

```bash
# Retriever
uv run python scripts/check_retrieval.py

# Generator
uv run python scripts/check_generator.py

# Тесты (18 штук)
uv run pytest tests/ -v
```

## Параметры

| Параметр | Значение | Описание |
|----------|---------|----------|
| `CHUNK_SIZE` | 40 | слов в чанке |
| `CHUNK_OVERLAP` | 10 | перекрытие |
| `TOP_K` | 3 | результатов поиска |
| `RELEVANCE_THRESHOLD` | 0.15 | порог отказа |
| `ngram_range` | (1,2) | уни- и биграммы |

## Индекс

- 97 документов → **194 чанка** → **3115 TF-IDF признаков**
- Векторизатор: `TfidfVectorizer(ngram_range=(1,2), sublinear_tf=True)`
- Поиск: cosine similarity через sklearn

## Контакты

Домашнее задание по курсу. Образец: [MaratNotes/rag-tutorial](https://github.com/MaratNotes/rag-tutorial)
