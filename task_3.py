import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json

URL = "https://www.cbr-xml-daily.ru/daily_json.js"
SAVE_FILE = 'resource/save.json'

currencies = {}
groups = {}


def load_currencies():
    global currencies
    try:
        response = requests.get(URL)
        if response.status_code == 200:
            data = response.json()
            currencies = data['Valute']
            update_currencies_list()
            messagebox.showinfo("Успех", f"Загружено {len(currencies)} валют")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка при загрузке: {str(e)}")


def update_currencies_list():
    listbox.delete(0, tk.END)
    for code, data in currencies.items():
        listbox.insert(tk.END, f"{code} - {data['Name']} - {data['Value']:.2f}₽")


def show_currency_details():
    selection = listbox.curselection()
    if not selection:
        messagebox.showwarning("Предупреждение", "Выберите валюту")
        return

    code = listbox.get(selection[0]).split(' - ')[0]
    if code in currencies:
        data = currencies[code]
        details = f"""
        Валюта: {code}
        Название: {data['Name']}
        Номинал: {data['Nominal']}
        Курс: {data['Value']:.4f} ₽
        Предыдущий курс: {data['Previous']:.4f} ₽
        """
        messagebox.showinfo(f"Детали валюты {code}", details)


def create_group():
    group_name = group_entry.get().strip()
    if not group_name:
        messagebox.showwarning("Предупреждение", "Введите название группы")
        return

    if group_name in groups:
        messagebox.showwarning("Предупреждение", "Группа уже существует")
        return

    groups[group_name] = []
    update_groups_combo()
    group_entry.delete(0, tk.END)


def update_groups_combo():
    groups_combo['values'] = list(groups.keys())
    if groups:
        groups_combo.set(list(groups.keys())[0])


def add_to_group():
    if not groups:
        messagebox.showwarning("Предупреждение", "Сначала создайте группу")
        return

    selection = listbox.curselection()
    if not selection:
        messagebox.showwarning("Предупреждение", "Выберите валюту")
        return

    group_name = groups_combo.get()
    if not group_name:
        messagebox.showwarning("Предупреждение", "Выберите группу")
        return

    code = listbox.get(selection[0]).split(' - ')[0]
    if code not in groups[group_name]:
        groups[group_name].append(code)
        update_group_display()
    else:
        messagebox.showinfo("Информация", f"Валюта {code} уже в группе")


def remove_from_group():
    if not groups:
        return

    selection = group_listbox.curselection()
    if not selection:
        messagebox.showwarning("Предупреждение", "Выберите валюту в группе")
        return

    group_name = groups_combo.get()
    code = group_listbox.get(selection[0]).split(' - ')[0]

    if code in groups[group_name]:
        groups[group_name].remove(code)
        update_group_display()


def update_group_display():
    group_listbox.delete(0, tk.END)
    group_name = groups_combo.get()
    if group_name and group_name in groups:
        for code in groups[group_name]:
            if code in currencies:
                data = currencies[code]
                group_listbox.insert(tk.END, f"{code} - {data['Name']} - {data['Value']:.2f}₽")


def delete_group():
    if not groups:
        return

    group_name = groups_combo.get()
    if messagebox.askyesno("Подтверждение", f"Удалить группу '{group_name}'?"):
        del groups[group_name]
        update_groups_combo()
        group_listbox.delete(0, tk.END)


def save_groups():
    try:
        with open(SAVE_FILE, 'w', encoding='utf-8') as f:
            json.dump(groups, f, ensure_ascii=False, indent=2)
        messagebox.showinfo("Успех", "Группы сохранены")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка сохранения: {str(e)}")


def load_groups():
    global groups
    try:
        with open(SAVE_FILE, 'r', encoding='utf-8') as f:
            groups = json.load(f)
        update_groups_combo()
    except FileNotFoundError:
        pass
    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка загрузки: {str(e)}")


def on_group_select(event):
    update_group_display()


root = tk.Tk()
root.title("Курсы валют")
root.geometry("800x550")

top_frame = tk.Frame(root)
top_frame.pack(fill=tk.X)

tk.Button(top_frame, text="Загрузить курсы", command=load_currencies).pack(side=tk.LEFT)
tk.Button(top_frame, text="Сохранить группы", command=save_groups).pack(side=tk.LEFT)
tk.Button(top_frame, text="Загрузить группы", command=load_groups).pack(side=tk.LEFT)

main_frame = tk.Frame(root)
main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

left_frame = tk.LabelFrame(main_frame, text="Все валюты")
left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

listbox = tk.Listbox(left_frame)
listbox.pack(fill=tk.BOTH, expand=True)

left_buttons = tk.Frame(left_frame)
left_buttons.pack(fill=tk.X)
tk.Button(left_buttons, text="Детали", command=show_currency_details).pack(side=tk.LEFT)
tk.Button(left_buttons, text="→ В группу", command=add_to_group).pack(side=tk.LEFT)

right_frame = tk.LabelFrame(main_frame, text="Группы валют")
right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

create_frame = tk.Frame(right_frame)
create_frame.pack(fill=tk.X)

group_entry = tk.Entry(create_frame)
group_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
tk.Button(create_frame, text="Создать", command=create_group).pack(side=tk.RIGHT)

select_frame = tk.Frame(right_frame)
select_frame.pack(fill=tk.X)

tk.Label(select_frame, text="Группа:").pack(side=tk.LEFT)
groups_combo = ttk.Combobox(select_frame, state="readonly")
groups_combo.pack(side=tk.LEFT, fill=tk.X, expand=True)
groups_combo.bind('<<ComboboxSelected>>', on_group_select)

group_listbox = tk.Listbox(right_frame)
group_listbox.pack(fill=tk.BOTH, expand=True)

group_buttons = tk.Frame(right_frame)
group_buttons.pack(fill=tk.X)
tk.Button(group_buttons, text="Удалить из группы", command=remove_from_group).pack(side=tk.LEFT)
tk.Button(group_buttons, text="Удалить группу", command=delete_group).pack(side=tk.LEFT)

load_currencies()
load_groups()

root.mainloop()