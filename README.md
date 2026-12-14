# Графический редактор и проект «Антиметерная пушка»

Учебный проект на Python для обработки растровых изображений (исключительно в оттенках серого / grayscale) и анализа метрических данных.

## Установка и зависимости
```bash
pip install pillow matplotlib numpy pandas ipywidgets
```

## Структура проекта
- `src/` — исходный код и блокнот Google Colab
- `data/` — исходные метрические данные (`metrics_data.csv`)
- `output/` — сгенерированные изображения, слои и PDF-отчеты
- `docs/` — дополнительная документация

## Пример использования
```python
from PIL import Image
canvas = Image.new("L", (400, 400), color=255)
canvas.save("output/canvas.png")
```
