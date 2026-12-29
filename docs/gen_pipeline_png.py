"""Рисует PNG-версию схемы конвейера тем же расположением блоков, что и pipeline.drawio."""

from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1240, 940
BOX_X, BOX_W, BOX_H = 200, 420, 56
FILLS = {
    "event": ("#dae8fc", "#6c8ebf"),
    "format": ("#e1d5e7", "#9673a6"),
    "build": ("#d5e8d4", "#82b366"),
    "gate": ("#ffe6cc", "#d79b00"),
    "image": ("#d5e8d4", "#82b366"),
    "size": ("#ffe6cc", "#d79b00"),
    "smoke": ("#ffe6cc", "#d79b00"),
    "publish": ("#f8cecc", "#b85450"),
    "deploy": ("#dae8fc", "#6c8ebf"),
}
BLOCKS = [
    ("event", 40, "Событие запуска:\npush в main, pull_request, workflow_dispatch", None),
    ("format", 140, "source-format: проверка формата исходных текстов\n(вариант ALFA)", "остановка: нарушение формата"),
    ("build", 240, "build-test: матрица 2 компилятора × 2 режима\nи модульные тесты", "остановка: тесты не прошли"),
    ("gate", 340, "model-gate: улучшение над базовым уровнем ≥ 4 %", "остановка: модель хуже порога"),
    ("image", 440, "image: сборка образа indicators-api", None),
    ("size", 540, "предел размера образа: не больше 160 МБ", "остановка: образ слишком большой"),
    ("smoke", 640, "дымовой тест:\n/health и /v1/series/ALFA?count=100", "остановка: сервис не отвечает"),
    ("publish", 740, "публикация образа с тегом sha-<id изменения>\n(только main)", None),
    ("deploy", 840, "выкладка и наблюдение после выпуска", None),
]


def load_font(name, size):
    for path in (f"C:/Windows/Fonts/{name}", f"/usr/share/fonts/truetype/dejavu/{name}"):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    image = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(image)
    body = load_font("arial.ttf", 14)
    small = load_font("arial.ttf", 13)
    title = load_font("arialbd.ttf", 20)

    draw.text((BOX_X, 6), "Конвейер выпуска проекта quantflow", fill="#202020", font=title)

    for key, y, text, warning in BLOCKS:
        fill, stroke = FILLS[key]
        draw.rounded_rectangle(
            (BOX_X, y, BOX_X + BOX_W, y + BOX_H), radius=8, fill=fill, outline=stroke, width=2
        )
        draw.multiline_text(
            (BOX_X + 14, y + 10), text, fill="#202020", font=body, spacing=4
        )
        if warning:
            draw.text((BOX_X + BOX_W + 40, y + 18), warning, fill="#c00000", font=small)

    for index in range(len(BLOCKS) - 1):
        x = BOX_X + BOX_W // 2
        top = BLOCKS[index][1] + BOX_H
        bottom = BLOCKS[index + 1][1]
        draw.line((x, top, x, bottom - 10), fill="#506070", width=2)
        draw.polygon(
            [(x - 6, bottom - 11), (x + 6, bottom - 11), (x, bottom)], fill="#506070"
        )

    image.save("pipeline.png")
    print("pipeline.png сохранён")


if __name__ == "__main__":
    main()
