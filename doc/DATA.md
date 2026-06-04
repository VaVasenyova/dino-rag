# Данные: Dinosaur Genera Dataset

## Источник

- **Kaggle:** [Dinosaur Genera Dataset](https://www.kaggle.com/datasets/canozensoy/dinosaur-genera-dataset)
- **Оригинал:** Natural History Museum (nhm.ac.uk)
- **В репозитории:** демо-датасет из 97 записей, сгенерированных скриптом `scripts/generate_dataset.py`

## Содержание

Каждая запись описывает один род динозавров:

| Поле | Описание | Пример |
|------|----------|--------|
| `id` | Уникальный идентификатор | `"1"` |
| `title` | Название рода | `"Tyrannosaurus"` |
| `diet` | Тип питания | `"Carnivore"` |
| `period` | Геологический период | `"Late Cretaceous"` |
| `lived_in` | Место находки ископаемых | `"USA, Canada"` |
| `type` | Тип динозавра | `"Large theropod"` |
| `length_m` | Длина тела (метры) | `12.0` |
| `taxonomy` | Таксономия | `"Theropoda > Tyrannosauridae"` |
| `named_by` | Кем описан | `"Henry Fairfield Osborn"` |
| `year_named` | Год описания | `1905` |
| `text` | Сводный текст для индексации | *см. ниже* |

## Поле `text`

Из всех полей собирается один текст для TF-IDF-индексации:

```
{Name} is a {type} dinosaur that lived during the {period} period ({mya} mya).
Diet: {diet}. Found in: {lived_in}. Length: {length} meters.
Taxonomy: {taxonomy}. Named by {named_by} in {year}.
{description}
```

## Статистика датасета

| Показатель | Значение |
|------------|---------|
| Записей | 97 |
| Чанков (CHUNK_SIZE=40, OVERLAP=10) | 194 |
| TF-IDF признаков | ~3115 |

### По диете
- Herbivore: 49
- Carnivore: 36
- Omnivore: 7
- Piscivore: 5

### По периоду
- Cretaceous: 74
- Jurassic: 19
- Triassic: 4

## Препроцессинг

1. CSV → JSON через `scripts/generate_dataset.py`
2. Удалены дубли по имени
3. Пустые поля (`nan`) исключены из `text`
4. Тексты нормализованы (strip)

## Как использовать реальный датасет Kaggle

```bash
pip install kaggle
kaggle datasets download -d canozensoy/dinosaur-genera-dataset
unzip dinosaur-genera-dataset.zip -d data/raw/
# Затем адаптировать scripts/generate_dataset.py под реальные колонки CSV
```
