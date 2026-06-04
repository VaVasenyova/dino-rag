# Улучшения DinoRAG

## Реализованные улучшения (vs базовый pipeline)

### 1. Биграммы в TF-IDF (`ngram_range=(1, 2)`)
Стандартный pipeline использует только отдельные слова. Добавлены биграммы:
```python
vectorizer = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)
```
Это позволяет находить "tail club", "long neck", "Late Cretaceous" как единые признаки.

### 2. Sublinear TF-масштабирование
`sublinear_tf=True` заменяет `tf` на `1 + log(tf)`, снижая вес слов с высокой частотой.

### 3. Метаданные в чанках
Каждый чанк хранит не только текст, но и `diet`, `period`, `lived_in` — для фильтрации в UI.

### 4. Дедупликация источников
Генератор убирает чанки из одного документа, показывая каждый динозавр не более одного раза.

### 5. Визуализация score в UI
Bar-chart релевантности источников прямо в Streamlit.

## Направления дальнейших улучшений

### Краткосрочные
- [ ] Фильтрация по диете/периоду (metadata filtering) в sidebar
- [ ] Поиск на русском (multilingual TF-IDF или перевод)
- [ ] Autocomplete подсказки в поле ввода

### Среднесрочные
- [ ] Заменить TF-IDF на sentence-transformers (`paraphrase-multilingual-MiniLM-L12-v2`)
  — это даст семантический поиск: "meat-eater" найдёт "Carnivore"
- [ ] Добавить BM25 как альтернативный retriever (библиотека `rank_bm25`)
- [ ] Hybrid retrieval: TF-IDF + dense vectors, объединённые через RRF

### Долгосрочные
- [ ] Подключить реальную LLM (Anthropic API) для генерации связного ответа
- [ ] Добавить 1000+ записей из полного Kaggle-датасета
- [ ] FAISS/Chroma для векторного хранилища вместо numpy matrix
