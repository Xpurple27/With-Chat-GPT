import datetime
import json
from urllib import error, request

class AIAssistant:
    """Simple command-line AI assistant."""

    def __init__(self):
        self.reminders = []

    def set_reminder(self, text: str) -> str:
        self.reminders.append(text)
        return f"Pengingat ditambahkan: {text}"

    def current_time(self) -> str:
        return datetime.datetime.now().strftime("%H:%M:%S")

    def current_date(self) -> str:
        return datetime.date.today().isoformat()

    def wiki_summary(self, query: str) -> str:
        """Return a short summary from Wikipedia."""
        url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query}"
        req = request.Request(url, headers={"User-Agent": "AIAssistant/1.0"})
        try:
            with request.urlopen(req, timeout=5) as resp:
                if resp.status == 200:
                    data = json.load(resp)
                    return data.get("extract") or "Ringkasan tidak ditemukan."
        except error.URLError:
            pass
        return "Maaf, saya tidak dapat mengambil informasi tersebut."

    def handle(self, text: str) -> str:
        t = text.lower()
        if "ingatkan" in t or "reminder" in t:
            return self.set_reminder(text)
        if any(k in t for k in ["waktu", "jam", "time"]):
            return f"Sekarang pukul {self.current_time()}"
        if any(k in t for k in ["tanggal", "date"]):
            return f"Hari ini tanggal {self.current_date()}"
        if t.startswith("apa itu"):
            query = t.replace("apa itu", "").strip().replace(" ", "_")
            if query:
                return self.wiki_summary(query)
        return "Maaf, saya belum mengerti perintah Anda."


def main():
    assistant = AIAssistant()
    print("Selamat datang di AI Asisten. Ketik 'keluar' untuk berhenti.")
    while True:
        try:
            user = input("Anda: ")
        except EOFError:
            break
        if user.lower() in {"keluar", "exit", "quit"}:
            break
        response = assistant.handle(user)
        print(f"Asisten: {response}")


if __name__ == "__main__":
    main()
