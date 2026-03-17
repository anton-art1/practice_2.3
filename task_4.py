import requests
import tkinter as tk
from tkinter import scrolledtext, messagebox

URL = "https://api.github.com"


def getUserProfile(username):
    url = f"{URL}/users/{username}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            result = "\n" + "=" * 50 + "\n"
            result += f"Профиль пользователя: {data.get('login')}\n"
            result += "=" * 50 + "\n"
            result += f"Имя: {data.get('name', 'Не указано')}\n"
            result += f"Ссылка на профиль: {data.get('html_url')}\n"
            result += f"Количество репозиториев: {data.get('public_repos')}\n"
            result += f"Количество подписчиков: {data.get('followers')}\n"
            result += f"Количество подписок: {data.get('following')}\n"
            result += "=" * 50 + "\n"
            return result
        else:
            return f"Ошибка: пользователь {username} не найден (код {response.status_code})"
    except Exception as e:
        return f"Ошибка подключения: {e}"


def getUserRepos(username):
    url = f"{URL}/users/{username}/repos"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            repos = response.json()
            if repos:
                result = f"\nРепозитории пользователя {username}:\n"
                result += "=" * 50 + "\n"
                for i, repo in enumerate(repos, 1):
                    result += f"{i}. {repo['name']}\n"
                    result += f"   Ссылка: {repo['html_url']}\n"
                    result += f"   Язык: {repo.get('language', 'Не указан')}\n"
                    result += f"   Видимость: {'Публичный' if not repo['private'] else 'Приватный'}\n"
                    result += f"   Ветка по умолчанию: {repo.get('default_branch')}\n"
                    result += "-" * 30 + "\n"
                return result
            else:
                return f"У пользователя {username} нет публичных репозиториев"
        else:
            return f"Ошибка при получении репозиториев (код {response.status_code})"
    except Exception as e:
        return f"Ошибка подключения: {e}"


def searchRepositories(query):
    url = f"{URL}/search/repositories"
    params = {
        'q': query,
        'sort': 'stars',
        'order': 'desc',
        'per_page': 10
    }
    try:
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            total = data['total_count']
            items = data['items']

            result = f"\nНайдено репозиториев по запросу '{query}': {total}\n"
            result += "=" * 50 + "\n"

            if items:
                for i, repo in enumerate(items, 1):
                    result += f"{i}. {repo['full_name']}\n"
                    result += f" - Ссылка: {repo['html_url']}\n"
                    result += f" - Язык: {repo.get('language', 'Не указан')}\n"
                    result += f" - Видимость: {'Публичный' if not repo.get('private', False) else 'Приватный'}\n"
                    result += f" - Ветка по умолчанию: {repo.get('default_branch', 'main')}\n"
                    result += f" - Дата создания: {repo.get('created_at', 'Не указано')[:10] if repo.get('created_at') else 'Не указано'}\n"
                    result += f" - Последнее обновление: {repo.get('updated_at', 'Не указано')[:10] if repo.get('updated_at') else 'Не указано'}\n"

                    description = repo.get('description')
                    if description is None:
                        description_text = "Нет описания"
                    else:
                        description_text = description

                    result += f"   Описание: {description_text}\n"
                    result += "-" * 30 + "\n"
            else:
                result += "Репозитории не найдены\n"
            return result
        else:
            return f"Ошибка при поиске (код {response.status_code})"
    except Exception as e:
        return f"Ошибка подключения: {e}"


def on_profile():
    username = entry.get()
    if username:
        result = getUserProfile(username)
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, result)
    else:
        messagebox.showwarning("Предупреждение", "Введите имя пользователя")


def on_repos():
    username = entry.get()
    if username:
        result = getUserRepos(username)
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, result)
    else:
        messagebox.showwarning("Предупреждение", "Введите имя пользователя")


def on_search():
    query = entry.get()
    if query:
        result = searchRepositories(query)
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, result)
    else:
        messagebox.showwarning("Предупреждение", "Введите поисковый запрос")


def clear_text():
    text_area.delete(1.0, tk.END)
    entry.delete(0, tk.END)


root = tk.Tk()
root.title("GitHub Explorer")
root.geometry("800x600")
root.resizable(True, True)

top_frame = tk.Frame(root, padx=10, pady=10)
top_frame.pack(fill=tk.X)

label = tk.Label(top_frame, text="Введите имя пользователя или название репозитория:")
label.pack(side=tk.LEFT)

entry = tk.Entry(top_frame, width=40)
entry.pack(side=tk.LEFT)

button_frame = tk.Frame(root, padx=10, pady=10)
button_frame.pack(fill=tk.X)

btn_profile = tk.Button(button_frame, text="Профиль", command=on_profile)
btn_profile.pack(side=tk.LEFT)

btn_repos = tk.Button(button_frame, text="Репозитории", command=on_repos)
btn_repos.pack(side=tk.LEFT)

btn_search = tk.Button(button_frame, text="Поиск", command=on_search)
btn_search.pack(side=tk.LEFT)

btn_clear = tk.Button(button_frame, text="Очистить", command=clear_text)
btn_clear.pack(side=tk.LEFT)

text_frame = tk.Frame(root, padx=10, pady=10)
text_frame.pack(fill=tk.BOTH, expand=True)

text_area = scrolledtext.ScrolledText(text_frame)
text_area.pack(fill=tk.BOTH, expand=True)

bottom_frame = tk.Frame(root)
bottom_frame.pack(fill=tk.X)

text_area.insert(tk.END, "Добро пожаловать в GitHub Explorer!\n\n")
text_area.insert(tk.END, "Инструкция:\n")
text_area.insert(tk.END, "1. Введите имя пользователя GitHub для просмотра профиля или репозиториев\n")
text_area.insert(tk.END, "2. Введите ключевые слова для поиска репозиториев\n")
text_area.insert(tk.END, "3. Нажмите соответствующую кнопку для получения информации\n")

root.mainloop()