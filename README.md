## Pycards
A desktop flashcard study app built with CustomTkinter. Organise cards into subjects, add question/answer pairs, and flip through them in a dedicated study view — all saved to a JSON file so your decks persist between sessions.

## Features
Subject Management — Create named subjects from the home screen; each subject shows a live card count and can be deleted with a single ✕ click.

Persistent Storage — All subjects and cards are stored in flashcards.json and reloaded on every launch, so decks survive restarts.

Add Cards — Inside a subject, enter a question and an answer and hit Add Card; empty fields are ignored and the card count updates immediately.

Study Mode — Launch a full-screen card view that shows one card at a time with a question/answer flip button and a position counter (e.g. "3 / 12").

Flip to Reveal — The Show Answer / Show Question button toggles between the two sides of the current card without losing your place.

Prev / Next Navigation — Step through cards with ◀ Prev and Next ▶ buttons; they disable automatically at the start and end of the deck.

Delete While Studying — Remove the current card from the deck mid-session; if it was the last card, you're returned to the subject screen automatically.

Transparent Dark UI — CustomTkinter's dark appearance mode with the blue default color theme, flat transparent buttons, and a bordered card box for the study view.

Live Status Labels — A status label on the home screen shows the total subject count, and the subject screen shows how many cards are in the deck.

## Technologies Used
| Technology | Purpose |
|---|---|
| `Python` | Application logic |
| `customtkinter` | Window, frames, entries, buttons, scrollable subject list, labels |
| `json` | Serialises subjects and cards to and from `flashcards.json` |
| `os` | Checks whether the history file exists before loading |
How to Use It
Install Python 3.8 or newer from python.org and make sure it's added to your PATH.

Install the dependency by running pip install customtkinter.

Save the code as pycards.py.

Open a terminal in the folder containing the file.

Run python pycards.py.

Type a subject name and click Add Subject. Click a subject to open it, enter a question and answer, and click Add Card. Click Study to begin flipping through the deck — use Show Answer to reveal the answer, ◀ Prev / Next ▶ to navigate, and Delete this card to remove the current card. Click Back to return to the subject, or ← Back to return to the home screen.

## Improvements
Add card editing — there's currently no way to fix a typo in an existing card; an edit button in the subject view would help.

Add search/filtering — the subject list only grows; a search box would make finding an old deck much faster.

Add spaced repetition — the study mode is a simple linear pass; tracking correct/incorrect answers and scheduling reviews would make it a real study tool.

Shuffle the deck — cards are always shown in insertion order; a shuffle toggle would improve recall practice.

Add import/export — decks are locked to flashcards.json; exporting to CSV or a shareable file would let users move decks between machines.

Cap or paginate the subject list — there's no limit on subjects or cards; a maximum or pagination would prevent unbounded growth in the scrollable frame.

