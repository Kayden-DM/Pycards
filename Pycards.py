import customtkinter as ctk
import json
import os


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

flashcards = "flashcards.json"

def load():
    if not os.path.exists(flashcards):
        return {}
    return json.load(open(flashcards))


def save(data):
    json.dump(data, open(flashcards, "w"), indent=2)
    refresh()


def refresh():
    for w in list_frame.winfo_children():
        w.destroy()

    for subj, cards in load().items():
        row = ctk.CTkFrame(list_frame)
        row.pack(fill="x", pady=2)

        ctk.CTkButton(row, text=f"{subj}  ({len(cards)})", anchor="w",
                      fg_color="transparent", hover_color="#333",
                      command=lambda s=subj: open_subject(s)
                      ).pack(side="left", fill="x", expand=True, padx=5)

        ctk.CTkButton(row, text="✕", width=30, fg_color="transparent",
                      hover_color="darkred",
                      command=lambda s=subj: save({k: v for k, v in load().items() if k != s})
                      ).pack(side="right", padx=5)

    status.configure(text=f"Subjects: {len(load())}")


def add_subject():
    s = entry_s.get().strip()
    if not s:
        return
    if s in load():
        return
    save({**load(), s: []})
    entry_s.delete(0, "end")


def open_subject(name):
    main_frame.pack_forget()
    study_frame.pack_forget()
    subj_frame.pack(fill="both", expand=True)

    for w in subj_frame.winfo_children():
        w.destroy()

    ctk.CTkLabel(subj_frame, text=name, font=("Arial", 22, "bold")).pack(pady=(15, 10))

    q_e = ctk.CTkEntry(subj_frame, placeholder_text="Question...")
    q_e.pack(pady=5, padx=20, fill="x")
    a_e = ctk.CTkEntry(subj_frame, placeholder_text="Answer...")
    a_e.pack(pady=5, padx=20, fill="x")


    def add_card():
        q = q_e.get().strip()
        a = a_e.get().strip()
        if not q or not a:
            return
        d = load()
        d[name].append({"question": q, "answer": a})
        save(d)
        q_e.delete(0, "end")
        a_e.delete(0, "end")
        status_label.configure(text=f"{len(load()[name])} cards")

    ctk.CTkButton(subj_frame, text="Add Card", width=120, command=add_card).pack(pady=8)

    status_label = ctk.CTkLabel(subj_frame, text=f"{len(load()[name])} cards",
                                font=("Arial", 12), text_color="gray")
    status_label.pack()

    ctk.CTkButton(subj_frame, text="Study", width=120, height=40,
                  command=lambda: start_study(name)).pack(pady=10)

    ctk.CTkButton(subj_frame, text="← Back", width=120, fg_color="transparent",
                  border_width=1, command=go_back).pack(pady=(5, 15))



study_index = 0
showing_answer = False
current_subject = None


def start_study(name):
    global study_index, showing_answer, current_subject
    current_subject = name
    study_index = 0
    showing_answer = False

    if len(load()[name]) == 0:
        return

    subj_frame.pack_forget()
    study_frame.pack(fill="both", expand=True)
    render_card()


def render_card():
    for w in study_frame.winfo_children():
        w.destroy()

    cards = load()[current_subject]
    card = cards[study_index]

    ctk.CTkLabel(study_frame, text=f"{study_index + 1} / {len(cards)}",
                 font=("Arial", 12), text_color="gray").pack(pady=(15, 5))

    card_box = ctk.CTkFrame(study_frame, corner_radius=20,
                            border_width=1, border_color="#444")
    card_box.pack(pady=15, padx=30, fill="both", expand=True)

    if showing_answer:
        content = card["answer"]
    else:
        content = card["question"]

    ctk.CTkLabel(card_box, text=content, font=("Arial", 20),
                 wraplength=320, justify="center").pack(expand=True, padx=25, pady=25)

    if showing_answer:
        btn_text = "Show Question"
    else:
        btn_text = "Show Answer"

    ctk.CTkButton(study_frame, text=btn_text, width=160, height=40,
                  command=flip).pack(pady=5)

    nav = ctk.CTkFrame(study_frame, fg_color="transparent")
    nav.pack(pady=10)

    if study_index > 0:
        prev_state = "normal"
    else:
        prev_state = "disabled"

    if study_index < len(cards) - 1:
        next_state = "normal"
    else:
        next_state = "disabled"

    ctk.CTkButton(nav, text="◀ Prev", width=100, state=prev_state,
                  command=prev_card).pack(side="left", padx=5)
    ctk.CTkButton(nav, text="Back", width=100, fg_color="transparent",
                  border_width=1, command=exit_study).pack(side="left", padx=5)
    ctk.CTkButton(nav, text="Next ▶", width=100, state=next_state,
                  command=next_card).pack(side="left", padx=5)

    ctk.CTkButton(study_frame, text="Delete this card", width=140, height=30,
                  fg_color="transparent", border_width=1,
                  hover_color="darkred", command=delete_card
                  ).pack(pady=(5, 15))


def flip():
    global showing_answer
    showing_answer = not showing_answer
    render_card()


def prev_card():
    global study_index, showing_answer
    study_index = study_index - 1
    showing_answer = False
    render_card()


def next_card():
    global study_index, showing_answer
    study_index = study_index + 1
    showing_answer = False
    render_card()


def delete_card():
    global study_index
    d = load()
    d[current_subject].pop(study_index)
    save(d)

    cards = load()[current_subject]
    if len(cards) == 0:
        exit_study()
        return
    if study_index >= len(cards):
        study_index = len(cards) - 1

    render_card()


def exit_study():
    study_frame.pack_forget()
    open_subject(current_subject)


def go_back():
    subj_frame.pack_forget()
    main_frame.pack(fill="both", expand=True)
    refresh()


root = ctk.CTk()
root.title("Pycards")
root.geometry("400x600")

main_frame = ctk.CTkFrame(root, fg_color="transparent")
main_frame.pack(fill="both", expand=True)

ctk.CTkLabel(main_frame, text="Pycards", font=("Arial", 24, "bold")).pack(pady=(20, 10))

entry_s = ctk.CTkEntry(main_frame, placeholder_text="Subject name...")
entry_s.pack(pady=5, padx=20, fill="x")
ctk.CTkButton(main_frame, text="Add Subject", width=120, command=add_subject).pack(pady=10)

list_frame = ctk.CTkScrollableFrame(main_frame, label_text="Subjects")
list_frame.pack(pady=10, padx=20, fill="both", expand=True)

status = ctk.CTkLabel(main_frame, text="Subjects: 0")
status.pack(pady=(5, 0))

subj_frame = ctk.CTkFrame(root, fg_color="transparent")
study_frame = ctk.CTkFrame(root, fg_color="transparent")

refresh()
root.mainloop()