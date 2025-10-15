import threading
import time
import pyttsx3
import tkinter as tk
from tkinter import ttk, font, messagebox

speaking = threading.Event()
stop_flag = threading.Event()
engine_lock = threading.Lock()  # prevents overlapping pyttsx3 runs


def speak_text(words, voice, rate):
    global engine
    try:
        with engine_lock:
            engine = pyttsx3.init()
            voices = engine.getProperty("voices")
            engine.setProperty("voice", voices[0].id if voice == "Male" else voices[1].id if len(voices) > 1 else voices[0].id)
            engine.setProperty("rate", rate)

            speaking.set()
            stop_flag.clear()
            text = " ".join(words)

            def run_speech():
                try:
                    engine.say(text)
                    engine.runAndWait()
                except RuntimeError:
                    pass  # ignore re-entry errors safely

            t = threading.Thread(target=run_speech)
            t.start()

            for i in range(len(words)):
                if stop_flag.is_set():
                    engine.stop()
                    break
                root.after(0, highlight_word, i)
                time.sleep(0.35)
                root.after(0, unhighlight_word, i)

            t.join()

    except Exception as e:
        root.after(0, lambda: messagebox.showerror("TTS Error", str(e)))
    finally:
        speaking.clear()
        root.after(0, ready_status)


def prepare_text(text):
    text_widget.config(state="normal")
    text_widget.delete("1.0", tk.END)
    words = text.split()
    for i, w in enumerate(words):
        start = text_widget.index(tk.INSERT)
        text_widget.insert(tk.INSERT, w)
        end = text_widget.index(tk.INSERT)
        text_widget.tag_add(f"w{i}", start, end)
        if i != len(words) - 1:
            text_widget.insert(tk.INSERT, " ")
    text_widget.config(state="disabled")
    return words


def highlight_word(i):
    tag = f"w{i}"
    text_widget.config(state="normal")
    text_widget.tag_config(tag, background="#00ff66", foreground="#0f0f0f")
    text_widget.tag_raise(tag)
    text_widget.config(state="disabled")
    text_widget.see(f"{tag}.first")


def unhighlight_word(i):
    tag = f"w{i}"
    text_widget.config(state="normal")
    text_widget.tag_config(tag, background="#111111", foreground="#bfeebf")
    text_widget.config(state="disabled")


def ready_status():
    status_label.config(text="Ready", fg="#7ef2a3")


def speak_click():
    t = input_text.get("1.0", tk.END).strip()
    if not t:
        messagebox.showwarning("Warning", "Type some text first.")
        return
    words = prepare_text(t)
    voice = voice_var.get()
    rate = speed_scale.get()
    threading.Thread(target=speak_text, args=(words, voice, rate), daemon=True).start()
    status_label.config(text="Speaking...", fg="#00ff99")


def stop_click():
    stop_flag.set()
    try:
        with engine_lock:
            if 'engine' in globals():
                engine.stop()
    except Exception:
        pass
    status_label.config(text="Stopped", fg="#ff6666")


def clear_click():
    input_text.delete("1.0", tk.END)
    text_widget.config(state="normal")
    text_widget.delete("1.0", tk.END)
    text_widget.config(state="disabled")


root = tk.Tk()
root.title("Robospeaker 7.3")
root.geometry("760x520")
root.configure(bg="#0b0b0b")
root.resizable(False, False)

mono = font.Font(family="Consolas" if "Consolas" in font.families() else "Courier", size=12)

tk.Label(root, text="Robospeaker 7.3", font=("Consolas", 18, "bold"), fg="#7ef2a3", bg="#0b0b0b").pack(pady=(12, 6))

frame_in = tk.Frame(root, bg="#0b0b0b")
frame_in.pack(pady=8, padx=12, fill="x")

tk.Label(frame_in, text="Type text:", fg="#bfeebf", bg="#0b0b0b", font=mono).pack(anchor="w")
input_text = tk.Text(frame_in, height=6, font=mono, bg="#050505", fg="#bfeebf", insertbackground="#bfeebf", wrap="word")
input_text.pack(fill="x", pady=(6, 0))

ctrls = tk.Frame(root, bg="#0b0b0b")
ctrls.pack(pady=8)

tk.Label(ctrls, text="Voice:", fg="#bfeebf", bg="#0b0b0b", font=mono).grid(row=0, column=0, padx=(6, 4))
voice_var = tk.StringVar(value="Male")
voice_cb = ttk.Combobox(ctrls, textvariable=voice_var, values=["Male", "Female"], width=10, state="readonly")
voice_cb.grid(row=0, column=1, padx=(0, 12))

tk.Label(ctrls, text="Speed:", fg="#bfeebf", bg="#0b0b0b", font=mono).grid(row=0, column=2, padx=(6, 4))
speed_scale = tk.Scale(ctrls, from_=100, to=260, orient="horizontal", length=300)
speed_scale.set(180)
speed_scale.grid(row=0, column=3, padx=(0, 12))

btns = tk.Frame(root, bg="#0b0b0b")
btns.pack(pady=6)
tk.Button(btns, text="Speak", command=speak_click, width=12, bg="#1f8b4c", fg="#fff", font=mono).grid(row=0, column=0, padx=8)
tk.Button(btns, text="Stop", command=stop_click, width=12, bg="#b34747", fg="#fff", font=mono).grid(row=0, column=1, padx=8)
tk.Button(btns, text="Clear", command=clear_click, width=12, bg="#444444", fg="#fff", font=mono).grid(row=0, column=2, padx=8)

tk.Label(root, text="Live Highlight Preview:", fg="#bfeebf", bg="#0b0b0b", font=mono).pack(anchor="w", padx=12, pady=(8, 0))
text_widget = tk.Text(root, height=8, font=mono, bg="#070707", fg="#bfeebf", wrap="word", state="disabled", bd=0)
text_widget.pack(padx=12, pady=(6, 10), fill="both")

status_label = tk.Label(root, text="Ready", fg="#7ef2a3", bg="#0b0b0b", font=("Consolas", 12, "italic"))
status_label.pack(pady=(0, 12))

ready_status()
root.mainloop()
