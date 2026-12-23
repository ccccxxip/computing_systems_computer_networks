# Генератор разделов отзыва (LLM API / Ollama)

## Запуск (локально через Ollama)

1. Установите и запустите Ollama, скачайте модель:
```bash
brew install ollama
ollama serve &
ollama pull qwen2.5:1.5b
```
2. Запустите скрипт:
```bash
../.venv/bin/python generate_review.py
```

Результаты сохранятся в папку `output/` и выведутся в консоль.
