"""KuliahTodo: pencatat tugas dan tenggat untuk mahasiswa."""

import json
from datetime import datetime, timedelta
from pathlib import Path

TASKS_FILE = Path(__file__).parent / "tasks.json"
DATE_FORMAT = "%Y-%m-%d"
TIME_FORMAT = "%H:%M"
DUE_FORMAT = f"{DATE_FORMAT} {TIME_FORMAT}"
ADD_USAGE = "add <mata_kuliah> <YYYY-MM-DD> <HH:MM> <judul>"
UPCOMING_DAYS = 7


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2, ensure_ascii=False)


def load_tasks():
    if not TASKS_FILE.exists():
        return []
    try:
        with open(TASKS_FILE, encoding="utf-8") as file:
            tasks = json.load(file)
    except (json.JSONDecodeError, OSError):
        tasks = None
    if not isinstance(tasks, list):
        print("Peringatan: tasks.json rusak, memulai dengan daftar kosong")
        return []
    return tasks


def parse_text(text, text_format):
    """Return datetime, atau None jika teks tidak sesuai format."""
    try:
        parsed = datetime.strptime(text, text_format)
    except ValueError:
        return None
    # strptime menerima "2026-2-3"; cek ulang agar format harus persis.
    if parsed.strftime(text_format) != text:
        return None
    return parsed


def parse_due(date_text, time_text):
    """Return datetime tenggat, atau None setelah mencetak pesan error."""
    date = parse_text(date_text, DATE_FORMAT)
    if date is None:
        print("Format tanggal harus YYYY-MM-DD")
        return None
    time = parse_text(time_text, TIME_FORMAT)
    if time is None:
        print("Format jam harus HH:MM (00:00 - 23:59)")
        return None
    return datetime.combine(date.date(), time.time())


def add_task(tasks, args):
    parts = args.split(maxsplit=3)
    if len(parts) < 4:
        print(f"Format salah. Gunakan: {ADD_USAGE}")
        return

    course, date_text, time_text, title = parts
    due = parse_due(date_text, time_text)
    if due is None:
        return
    if any(task["title"] == title for task in tasks):
        print(f"Tugas dengan judul '{title}' sudah ada")
        return

    tasks.append({
        "title": title,
        "course": course,
        "due": due.strftime(DUE_FORMAT),
        "done": False,
    })
    save_tasks(tasks)
    print(f"Tugas ditambahkan: {title} ({course}, {date_text} {time_text})")


def get_due(task):
    return datetime.strptime(task["due"], DUE_FORMAT)


def find_task(tasks, title):
    """Return tugas dengan judul sama persis, atau None setelah mencetak pesan error."""
    if not title:
        print("Judul tidak boleh kosong")
        return None
    for task in tasks:
        if task["title"] == title:
            return task
    print("Tugas tidak ditemukan")
    return None


def format_task(number, task):
    status = "selesai" if task["done"] else "belum"
    return f"{number}. {task['title']} | {task['course']} | {task['due']} | {status}"


def show_tasks(tasks):
    """Cetak tugas, urut dari tenggat terdekat."""
    for number, task in enumerate(sorted(tasks, key=get_due), start=1):
        print(format_task(number, task))


def list_tasks(tasks):
    if not tasks:
        print("Belum ada tugas")
        return
    show_tasks(tasks)


def mark_done(tasks, title):
    task = find_task(tasks, title)
    if task is None:
        return
    task["done"] = True
    save_tasks(tasks)
    print(f"Tugas '{title}' selesai")


def delete_task(tasks, title):
    task = find_task(tasks, title)
    if task is None:
        return
    tasks.remove(task)
    save_tasks(tasks)
    print(f"Tugas '{title}' dihapus")


def upcoming_tasks(tasks):
    now = datetime.now()
    deadline_limit = now + timedelta(days=UPCOMING_DAYS)
    upcoming = [
        task for task in tasks
        if not task["done"] and now <= get_due(task) <= deadline_limit
    ]
    if not upcoming:
        print(f"Tidak ada tugas dalam {UPCOMING_DAYS} hari ke depan")
        return
    show_tasks(upcoming)


def run_command(tasks, command, args):
    """Jalankan satu perintah. Return False jika app harus berhenti."""
    if command == "exit":
        return False
    elif command == "add":
        add_task(tasks, args)
    elif command == "list":
        list_tasks(tasks)
    elif command == "done":
        mark_done(tasks, args)
    elif command == "delete":
        delete_task(tasks, args)
    elif command == "upcoming":
        upcoming_tasks(tasks)
    elif command:
        print(f"Perintah '{command}' tidak dikenal")
    return True


def main():
    tasks = load_tasks()
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        command, _, args = line.partition(" ")
        if not run_command(tasks, command, args.strip()):
            break
    print("Bye!")


if __name__ == "__main__":
    main()