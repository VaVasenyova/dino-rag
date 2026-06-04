# Submission

## Репозиторий

https://github.com/YOUR_USERNAME/dino-rag

*(замените YOUR_USERNAME на ваш логин)*

## Датасет

**Dinosaur Genera Dataset** (Kaggle: `canozensoy/dinosaur-genera-dataset`)
- 97 динозавров → 194 чанка → 3115 TF-IDF признаков
- Поля: name, diet, period, lived_in, type, length, taxonomy, named_by

## Demo-вопросы с ответами

### 1. What did T. rex eat?
**Ответ:** Найдены: Zhuchengtyrannus (doc#53, score=0.165), Qianzhousaurus (doc#54, score=0.154)  
Massive Chinese tyrannosaurid... Named after a Mongolian word...

### 2. Dinosaurs that lived in Argentina
**Ответ:** Eoraptor (doc#30, score=0.211), Unenlagia (doc#92, score=0.197), Dreadnoughtus (doc#56, score=0.156)

### 3. Armored dinosaur with tail club
**Ответ:** Ankylosaurus (doc#7, score=0.301), Edmontonia (doc#64, score=0.263), Tarchia (doc#91, score=0.240)

## Negative-вопрос

**Запрос:** "How to cook pasta"  
**Ответ:** 🔍 Этот вопрос выходит за пределы базы данных динозавров.  
**Score лучшего результата:** 0.144 < порог 0.15 → корректный отказ ✅

## Тесты

18 тестов, все green:
- `tests/test_chunker.py` — 6 тестов
- `tests/test_retriever.py` — 7 тестов
- `tests/test_generator.py` — 5 тестов
