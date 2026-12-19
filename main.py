import flet as ft
import requests

# <<< СЮДА ВСТАВЬ СВОЙ API-КЛЮЧ
API_KEY = "xai-IxPM0FXVm11Gr0CZ00rNuNpEHxBwawg9" # замени на свой ключ
# ЗАМЕНИ НА СВОЙ КЛЮЧ


def main(page: ft.Page):
    page.title = "SmartAs"
    page.bgcolor = "#000000"
    page.padding = 10
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.DARK

    chat = ft.ListView(expand=True, spacing=10, auto_scroll=True)

    def add_message(text, is_user=True):
        bubble = ft.Container(
            content=ft.Text(text, color="white", size=14),
            bgcolor="#007AFF" if is_user else "#2C2C2E",
            padding=ft.padding.symmetric(horizontal=12, vertical=8),
            border_radius=ft.border_radius.only(
                top_left=18,
                top_right=18,
                bottom_left=4 if is_user else 18,
                bottom_right=18 if is_user else 4,
            ),
            margin=ft.margin.only(left=40 if is_user else 0, right=0 if is_user else 40),
        )
        chat.controls.append(bubble)
        page.update()

    # Приветственное сообщение
    add_message("Привет! 👋 Я SmartAs — ИИ на базе Grok", is_user=False)

    message_input = ft.TextField(
        hint_text="Сообщение...",
        hint_style=ft.TextStyle(color="#8E8E93"),
        text_style=ft.TextStyle(color="white"),
        bgcolor="#1C1C1E",
        border_color="#3A3A3C",
        focused_border_color="#00E5FF",
        border_radius=22,
        cursor_color="#00E5FF",
        height=40,
        expand=True,
    )

    def send_click(e):
        if not message_input.value or not message_input.value.strip():
            return

        user_text = message_input.value.strip()
        add_message(user_text, is_user=True)
        message_input.value = ""
        page.update()

        # Показываем "Думаю..."
        thinking = ft.Container(
            content=ft.Text("Думаю...", color="#8E8E93", size=13),
            padding=10,
        )
        chat.controls.append(thinking)
        page.update()

        try:
            response = requests.post(
                "https://api.x.ai/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "grok-3",
                    "messages": [
                        {"role": "system", "content": "Ты — SmartAs, полезный и дружелюбный ИИ-ассистент."},
                        {"role": "user", "content": user_text},
                    ],
                    "max_tokens": 400,
                    "temperature": 0.7,
                },
                timeout=40,
            )

            if response.status_code == 200:
                reply = response.json()["choices"][0]["message"]["content"]
            else:
                reply = f"Ошибка API: {response.status_code}"
        except Exception as err:
            reply = f"Ошибка соединения:\n{err}"

        # Убираем "Думаю..."
        chat.controls.pop()
        add_message(reply, is_user=False)

    message_input.on_submit = send_click

    send_btn = ft.Container(
        content=ft.Icon(ft.Icons.ARROW_UPWARD_ROUNDED, color="white", size=20),
        width=40,
        height=40,
        bgcolor="#00B4D8",
        border_radius=20,
        alignment=ft.alignment.center,
        on_click=send_click,
    )

    input_bar = ft.Container(
        content=ft.Row(
            [message_input, send_btn],
            spacing=8,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        padding=ft.padding.symmetric(horizontal=10, vertical=8),
        bgcolor="#1C1C1E",
        border_radius=25,
    )

    # === Статус-бар (имитация iPhone) ===
    status_bar = ft.Container(
        content=ft.Row(
            [
                ft.Text("9:41", size=12, color="white", weight=ft.FontWeight.W_600),
                ft.Row(
                    [
                        ft.Icon(ft.Icons.SIGNAL_CELLULAR_ALT, size=14, color="white"),
                        ft.Icon(ft.Icons.WIFI, size=14, color="white"),
                        ft.Icon(ft.Icons.BATTERY_FULL, size=14, color="white"),
                    ],
                    spacing=3,
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        ),
        padding=ft.padding.symmetric(horizontal=16, vertical=6),
    )

    # Заголовок чата
    chat_header = ft.Container(
        content=ft.Text("SmartAs", size=16, weight=ft.FontWeight.BOLD, color="white"),
        alignment=ft.alignment.center,
        padding=10,
    )

    # Основной "телефон"
    phone = ft.Container(
        content=ft.Column(
            [
                status_bar,
                chat_header,
                ft.Container(content=chat, expand=True, padding=10),
                input_bar,
            ],
            spacing=0,
        ),
        width=320,
        height=580,
        bgcolor="#000000",
        border_radius=35,
        border=ft.border.all(6, "#1C1C1E"),
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        shadow=ft.BoxShadow(blur_radius=25, color="#00000080"),
    )

    page.add(phone)


ft.app(target=main)
