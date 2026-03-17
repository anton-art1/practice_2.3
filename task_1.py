import tkinter as tk
import requests


def check_url(url):
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return "доступен", response.status_code
        elif response.status_code == 403:
            return "вход запрещен", response.status_code
        elif response.status_code == 404:
            return "не найден", response.status_code
        elif response.status_code >= 500:
            return "ошибка сервера", response.status_code
        else:
            return "неизвестный код", response.status_code
    except requests.exceptions.ConnectionError:
        return "не доступен (нет соединения)", None
    except requests.exceptions.Timeout:
        return "не доступен (таймаут)", None
    except Exception as e:
        return f"ошибка: {str(e)[:30]}", None


def check_all_urls():
    root.update()

    urls = [
        "https://github.com/",
        "https://www.binance.com/en",
        "https://tomtit.tomsk.ru/",
        "https://jsonplaceholder.typicode.com/",
        "https://moodle.tomtit-tomsk.ru/"
    ]

    for url in urls:
        status, code = check_url(url)

        if code:
            result = f"{url} – {status} – {code}\n"
        else:
            result = f"{url} – {status}\n"

        try:
            text_area.insert(tk.END, result)
            text_area.see(tk.END)
            root.update()
        except:
            break

root = tk.Tk()
root.title("Проверка доступности сайтов")
root.geometry("500x400")

label = tk.Label(root, text="Проверка доступности веб-сайтов", font=("Arial", 14, "bold"))
label.pack()

btn_check = tk.Button(root, text="Начать проверку", command=check_all_urls, bg="#4CAF50")
btn_check.pack(pady=10)

text_frame = tk.Frame(root)
text_frame.pack()

text_area = tk.Text(text_frame)

text_area.pack()

root.mainloop()