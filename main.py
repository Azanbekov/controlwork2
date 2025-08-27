import flet as ft
from db import main_db

def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    product_list = ft.Column()
    bought_counter = ft.Text()
    filter_type = "all"

    def load_products():
        product_list.controls.clear()
        bought_count = 0

        for product_id, name, quantity, bought in main_db.get_products(filter_type):
            if bought:
                bought_count += 1
            product_list.controls.append(create_product_row(product_id, name, quantity, bought))

        bought_counter.value = f"Куплено товаров: {bought_count}"
        page.update()

    def create_product_row(product_id, name, quantity, bought):
        checkbox = ft.Checkbox(value=bool(bought), on_change=lambda e: toggle_bought(product_id, e.control.value))
        name_text = ft.Text(value=name)
        quantity_text = ft.Text(value=f"{quantity} шт")
        delete_btn = ft.IconButton(icon=ft.Icons.DELETE, on_click=lambda e: delete_product(product_id))
        return ft.Row(
            [checkbox, name_text, quantity_text, delete_btn],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        )

    def add_product(_):
        if name_input.value and quantity_input.value.isdigit():
            main_db.add_product(name_input.value, int(quantity_input.value))
            name_input.value = ""
            quantity_input.value = ""
            load_products()

    def toggle_bought(product_id, is_bought):
        main_db.set_bought(product_id, int(is_bought))
        load_products()

    def delete_product(product_id):
        main_db.delete_product(product_id)
        load_products()

    def set_filter(new_filter):
        nonlocal filter_type
        filter_type = new_filter
        load_products()

    name_input = ft.TextField(label="Товар", expand=True)
    quantity_input = ft.TextField(label="Кол-во", width=100)
    add_button = ft.ElevatedButton("Добавить", on_click=add_product)

    filter_buttons = ft.Row([
        ft.ElevatedButton("Все", on_click=lambda e: set_filter("all")),
        ft.ElevatedButton("Купленные", on_click=lambda e: set_filter("bought")),
        ft.ElevatedButton("Не купленные", on_click=lambda e: set_filter("not_bought")),
    ])

    page.add(
        ft.Column([
            ft.Row([name_input, quantity_input, add_button]),
            filter_buttons,
            bought_counter,
            product_list
        ])
    )

    load_products()

if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)
