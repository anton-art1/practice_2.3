import psutil
import tkinter as tk


def update_data():
    cpu = psutil.cpu_percent()
    memory = psutil.virtual_memory()
    disks = psutil.disk_partitions()

    cpu_label.config(text=f"CPU: {cpu}%")
    cpu_bar.delete("all")
    cpu_bar.create_rectangle(0, 0, cpu * 3, 20, fill="green")

    ram_gb = memory.used / (1024 ** 3)
    ram_label.config(text=f"RAM: {ram_gb:.2f} ГБ ({memory.percent}%)")
    ram_bar.delete("all")
    ram_bar.create_rectangle(0, 0, memory.percent * 3, 20, fill="blue")

    disk_text = "Диски:\n"
    for disk in disks:
        try:
            usage = psutil.disk_usage(disk.mountpoint)
            disk_text += f"{disk.device}: {usage.percent}% ({usage.used // (1024 ** 3)}/{usage.total // (1024 ** 3)} ГБ)\n"
        except:
            disk_text += f"{disk.device}: ошибка доступа\n"
    disk_label.config(text=disk_text)

    root.after(5000, update_data)


root = tk.Tk()
root.title("Системный монитор")
root.geometry("400x250")

tk.Label(root, text="ЗАГРУЗКА CPU", font=('Arial', 10, 'bold')).pack(pady=(10, 0))
cpu_label = tk.Label(root, text="CPU: 0%")
cpu_label.pack()
cpu_bar = tk.Canvas(root, width=300, height=20, bg='lightgray')
cpu_bar.pack()

tk.Label(root, text="ОПЕРАТИВНАЯ ПАМЯТЬ", font=('Arial', 10, 'bold')).pack(pady=(10, 0))
ram_label = tk.Label(root, text="RAM: 0 ГБ (0%)")
ram_label.pack()
ram_bar = tk.Canvas(root, width=300, height=20, bg='lightgray')
ram_bar.pack()

tk.Label(root, text="ДИСКОВОЕ ПРОСТРАНСТВО", font=('Arial', 10, 'bold')).pack(pady=(10, 0))
disk_label = tk.Label(root, text="Диски:\n")
disk_label.pack()

update_data()

root.mainloop()