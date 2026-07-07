import flet as ft


def main(page: ft.Page):
    # Настройка страницы
    page.title = "Менеджер чтения книг"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 20
    page.scroll = ft.ScrollMode.AUTO

    # Заголовок приложения
    title = ft.Text(
        "📚 Менеджер чтения книг",
        size=30,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE_700
    )

    # Поля ввода
    book_title_field = ft.TextField(
        label="Название книги",
        hint_text="Введите название книги",
        width=400,
        border_color=ft.Colors.BLUE_400
    )

    author_field = ft.TextField(
        label="Автор",
        hint_text="Введите имя автора",
        width=400,
        border_color=ft.Colors.BLUE_400
    )

    # Контейнер для списка книг
    books_list = ft.Column(
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        spacing=10
    )

    def show_snackbar(message, color):
        """Вспомогательная функция для показа уведомлений"""
        page.snack_bar = ft.SnackBar(
            content=ft.Text(message),
            bgcolor=color
        )
        page.snack_bar.open = True
        page.update()

    def add_book(e):
        # Проверка на пустые поля
        if not book_title_field.value or not author_field.value:
            show_snackbar("Пожалуйста, заполните все поля!", ft.Colors.RED_400)
            return

        # Сохраняем значения перед очисткой
        book_title = book_title_field.value
        author = author_field.value

        # Создание текста с процентом прочитанного
        progress_text = ft.Text(
            f"Прочитано: 0%",
            size=14,
            weight=ft.FontWeight.W_500,
            color=ft.Colors.GREEN_700
        )

        # Создание ползунка для процента прочитанного
        def slider_changed(e):
            progress_text.value = f"Прочитано: {int(e.control.value)}%"
            progress_text.update()

        slider = ft.Slider(
            min=0,
            max=100,
            divisions=100,
            value=0,
            label="{value}%",
            width=300,
            active_color=ft.Colors.GREEN_400,
            inactive_color=ft.Colors.GREEN_100,
            on_change=slider_changed
        )

        # Создание кнопки удаления
        def delete_book(e):
            books_list.controls.remove(book_container)
            books_list.update()

        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE,
            icon_color=ft.Colors.RED_400,
            tooltip="Удалить книгу",
            on_click=delete_book
        )

        # Создание контейнера для книги
        book_container = ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Column([
                        ft.Text(
                            f"📖 {book_title}",
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color=ft.Colors.BLUE_900
                        ),
                        ft.Text(
                            f"✍️ {author}",
                            size=14,
                            color=ft.Colors.GREY_700
                        ),
                    ], spacing=5),
                    delete_button
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                slider,
                progress_text
            ], spacing=10),
            padding=15,
            border=ft.Border(
                left=ft.BorderSide(1, ft.Colors.BLUE_200),
                top=ft.BorderSide(1, ft.Colors.BLUE_200),
                right=ft.BorderSide(1, ft.Colors.BLUE_200),
                bottom=ft.BorderSide(1, ft.Colors.BLUE_200)
            ),
            border_radius=10,
            bgcolor=ft.Colors.BLUE_50,
            margin=ft.Margin(left=0, top=0, right=0, bottom=10)
        )

        # Добавление контейнера в список
        books_list.controls.append(book_container)

        # Очистка полей ввода
        book_title_field.value = ""
        author_field.value = ""

        # Обновление страницы
        page.update()

        # Показ уведомления об успехе
        show_snackbar(f"Книга '{book_title}' успешно добавлена!", ft.Colors.GREEN_400)

    # Кнопка добавления книги
    add_button = ft.ElevatedButton(
        content=ft.Row([
            ft.Icon(ft.Icons.ADD, color=ft.Colors.WHITE),
            ft.Text("Добавить книгу", color=ft.Colors.WHITE)
        ]),
        bgcolor=ft.Colors.BLUE_400,
        on_click=add_book,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=10)
        )
    )

    # Добавление элементов на страницу
    page.add(
        title,
        ft.Divider(height=20, color=ft.Colors.BLUE_200),
        ft.Text(
            "Добавьте новую книгу:",
            size=18,
            weight=ft.FontWeight.W_500
        ),
        book_title_field,
        author_field,
        add_button,
        ft.Divider(height=20, color=ft.Colors.BLUE_200),
        ft.Text(
            "Мои книги:",
            size=20,
            weight=ft.FontWeight.BOLD,
            color=ft.Colors.BLUE_700
        ),
        books_list
    )


ft.app(target=main)