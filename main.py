import flet as ft 
from db import main_db

def main_page(page: ft.Page):
    page.title = 'ToDo List'
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column()

    def view_task(task_id, task_text):
        task_field = ft.TextField(value=task_text, expand=True, read_only=True)

        def save_edit(_):
            main_db.update_task(task_id=task_id, new_task=task_field.value)
            task_field.read_only = True

        save_button = ft.IconButton(icon=ft.Icons.SAVE, on_click=save_edit)

        def enable_edit(_):
            if task_field.read_only == True:
                task_field.read_only = False
            else:
                task_field.read_only = True

        edit_button = ft.IconButton(icon=ft.Icons.EDIT, on_click=enable_edit)

        return ft.Row([task_field, edit_button, save_button])


    def add_task(_):
        if task_input.value:
            task_text = task_input.value.strip()
            task_id = main_db.add_task_db(task=task_text)
            # print(task_id)
            task_list.controls.append(view_task(task_id=task_id, task_text=task_text))
            task_input.value = ''

    task_input = ft.TextField(label='Введите задачу', on_submit=add_task, expand=True)
    add_task_button = ft.IconButton(icon=ft.Icons.SEND, on_click=add_task)

    row_main = ft.Row([task_input, add_task_button])

    page.add(row_main, task_list)

if __name__ == "__main__":
    main_db.init_db()
    ft.run(main_page)