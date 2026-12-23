import os
from pathlib import Path
import requests

DEFAULT_API_URL = "http://localhost:11434/v1/chat/completions"
DEFAULT_MODEL = "qwen2.5:1.5b"


def load_env_file(env_path: Path):
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def generate_review(template_text: str, work_fragment: str, api_url: str, model_name: str, api_key: str = "", folder_id: str = "") -> str:
    system_prompt = (
        "Ты опытный научный руководитель кафедры естественнонаучных дисциплин ИГУ "
        "Напиши разделы отзыва руководителя на студенческую работу строго по структуре шаблона "
        "и ИСКЛЮЧИТЕЛЬНО на основе фактов из предоставленного фрагмента работы. "
        "Не выдумывай несуществующие темы и технологии. Соблюдай согласование по роду с ФИО студента."
    )

    user_prompt = f"""Заполни разделы отзыва руководителя для конкретной студенческой работы, используя структуру шаблона и факты из фрагмента работы.

Обязательные разделы:
- Шапка отзыва (Тема, Студент, Руководитель)
- 1. Характеристика темы и задач работы
- 2. Оценка полученных результатов
- Заключение

Шаблон структуры:
{template_text}

Фрагмент работы студента:
{work_fragment}
"""

    headers = {"Content-Type": "application/json"}
    model_id = model_name

    if "yandex.net" in api_url:
        headers["Authorization"] = f"Api-Key {api_key}"
        model_id = f"gpt://{folder_id}/{model_name}"

    payload = {
        "model": model_id,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.4,
        "max_tokens": 1500,
    }

    resp = requests.post(api_url, headers=headers, json=payload, timeout=180)
    if resp.status_code != 200:
        raise RuntimeError(f"Ошибка API ({resp.status_code}): {resp.text}")

    data = resp.json()
    return data["choices"][0]["message"]["content"]


def main():
    base_dir = Path(__file__).resolve().parent
    load_env_file(base_dir / ".env")

    api_url = os.environ.get("LLM_API_URL", DEFAULT_API_URL)
    model_name = os.environ.get("LLM_MODEL", DEFAULT_MODEL)
    api_key = os.environ.get("YANDEX_API_KEY", "")
    folder_id = os.environ.get("YANDEX_FOLDER_ID", "")

    fragments_dir = base_dir / "fragments"
    output_dir = base_dir / "output"
    output_dir.mkdir(exist_ok=True)

    template_text = (fragments_dir / "template.txt").read_text(encoding="utf-8")

    work_files = sorted(p for p in fragments_dir.glob("*.txt") if p.name != "template.txt")
    for work_file in work_files:
        print(f"=== Генерация отзыва для: {work_file.name} (модель: {model_name}) ===")
        work_fragment = work_file.read_text(encoding="utf-8")
        result = generate_review(template_text, work_fragment, api_url, model_name, api_key, folder_id)

        out_path = output_dir / f"review_{work_file.name}"
        out_path.write_text(result, encoding="utf-8")

        print(result)
        print(f"\nСохранено в: {out_path}\n")


if __name__ == "__main__":
    main()
