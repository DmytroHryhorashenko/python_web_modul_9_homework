# Домашнє завдання #9 — Scrapy + MongoDB

Скрапінг сайту [quotes.toscrape.com](http://quotes.toscrape.com) за допомогою Scrapy з єдиною точкою входу `main.py`.

## Структура

- `main.py` — запуск краулера
- `quotes_toscrape/` — проєкт Scrapy (павук, pipeline, settings)
- `hw-mongodb-rabbit/` — завантаження JSON у MongoDB Atlas та попередні завдання (пошук, RabbitMQ)

## Встановлення

```bash
pip install -r requirements.txt
pip install -r hw-mongodb-rabbit/requirements.txt
```

## 1. Скрапінг

```bash
python main.py
```

Після виконання у `hw-mongodb-rabbit/data/` з’являться повні файли `quotes.json` та `authors.json` (усі сторінки сайту).

## 2. Завантаження в MongoDB

```bash
cd hw-mongodb-rabbit
python load_data.py
```

Скрипт автоматично очищає колекції `quotes` та `authors` перед імпортом.

Альтернатива: `python seed.py` (спочатку автори, потім цитати).

## 3. Пошук (попереднє ДЗ)

Потрібен локальний Redis:

```bash
python search.py
```

Команди: `name:Einstein`, `tag:life`, `tags:life,inspirational`, `exit`.
