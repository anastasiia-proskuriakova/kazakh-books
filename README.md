# kazakh-books

Каталог свободных текстов для приложения «Қазақша». Приложение скачивает `catalog.json` и файлы книг напрямую из этого репозитория.

Новые книги добавляет агент по расписанию (см. [AGENT.md](AGENT.md)) через pull request. Перед мержем проверь лицензию и качество текста.

## Формат

```
catalog.json
books/<id>/kk.txt   — казахский текст, UTF-8, один абзац на строку
books/<id>/ru.txt   — русский перевод (необязательно), столько же строк, сколько в kk.txt
```

Запись в `catalog.json`:

```json
{
  "id": "abai-qara-sozder",
  "title": "Қара сөздер",
  "author": "Абай Құнанбайұлы",
  "level": "B2",
  "description": "Короткое описание по-русски",
  "kz": "books/abai-qara-sozder/kk.txt",
  "ru": "books/abai-qara-sozder/ru.txt",
  "kzSource": "https://…",
  "ruSource": "https://…",
  "license": "public-domain",
  "added": "2026-12-02"
}
```

- `id` — латиница, цифры и дефисы, совпадает с именем папки.
- `level` — `A1`, `A2`, `B1`, `B2` или `C1`.
- `ru` и `ruSource` — `null`, если перевода нет.
- `license` — `public-domain`, `CC0`, `CC-BY` или `CC-BY-SA`.

Проверка перед мержем:

```bash
python3 scripts/validate.py
```
