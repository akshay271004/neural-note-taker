"""
Neural Note Taker - AI-powered note organizer
"""
import re
from datetime import datetime
from collections import Counter

def summarize(text: str, max_sentences: int = 3) -> str:
    """Extractive summarization using sentence scoring."""
    sentences = re.split(r'(?<=[.!?]) +', text)
    words = re.findall(r'\w+', text.lower())
    freq = Counter(words)
    scores = {s: sum(freq[w.lower()] for w in re.findall(r'\w+', s)) for s in sentences}
    top = sorted(scores, key=scores.get, reverse=True)[:max_sentences]
    return ' '.join(top)

class NoteStore:
    def __init__(self):
        self.notes = []

    def add(self, title: str, content: str):
        self.notes.append({
            "id": len(self.notes) + 1,
            "title": title,
            "content": content,
            "summary": summarize(content),
            "created_at": datetime.now().isoformat()
        })
        print(f"[+] Note '{title}' saved.")

    def list_notes(self):
        for note in self.notes:
            print(f"[{note['id']}] {note['title']} — {note['created_at']}")
            print(f"    Summary: {note['summary']}\n")

if __name__ == "__main__":
    store = NoteStore()
    store.add("Meeting Notes", "We discussed the roadmap. The team agreed on a two-week sprint. Next steps include design reviews and API integration.")
    store.add("Project Ideas", "Build a CLI tool for note taking. Use NLP to summarize. Add tagging and search features. Deploy on PyPI.")
    store.list_notes()
