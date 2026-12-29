import tkinter as tk

BG, CARD, TEXT, MUTED = "#EAF2F0", "#FFFFFF", "#12332F", "#5F7470"
MAIN, BLUE, RED = "#0F766E", "#2563EB", "#C2410C"
FONT = "Segoe UI"


def analyze(height_cm, weight_kg):
    """ترجع مؤشر الكتلة والحالة والنصيحة واللون"""
    h2 = (height_cm / 100) ** 2
    bmi = round(weight_kg / h2, 1)
    low, high = 18.5 * h2, 24.9 * h2
    healthy = f"الوزن المناسب لطولك من {low:.1f} إلى {high:.1f} كجم"

    if bmi < 18.5:
        return bmi, "محتاج تزيد", f"حوالي {low - weight_kg:.1f} كجم\n{healthy}", BLUE
    if bmi < 25:
        return bmi, "وزنك مناسب", healthy, MAIN
    return bmi, "محتاج تخس", f"حوالي {weight_kg - high:.1f} كجم\n{healthy}", RED


def calculate(event=None):
    try:
        height = float(height_entry.get().strip().replace("٫", ".").replace(",", "."))
        weight = float(weight_entry.get().strip().replace("٫", ".").replace(",", "."))
        if not (100 <= height <= 250 and 30 <= weight <= 300):
            raise ValueError
    except ValueError:
        bmi_label.config(text="")
        status_label.config(text="راجع البيانات", fg=RED)
        advice_label.config(text="الطول بالسنتيمتر من 100 إلى 250\nالوزن بالكيلو من 30 إلى 300")
        return

    bmi, status, advice, color = analyze(height, weight)
    bmi_label.config(text=f"مؤشر كتلة الجسم: {bmi}")
    status_label.config(text=status, fg=color)
    advice_label.config(text=advice)


def make_entry(parent, title):
    tk.Label(parent, text=title, font=(FONT, 12), bg=CARD, fg=TEXT).pack(anchor="e")
    entry = tk.Entry(parent, font=(FONT, 16), justify="center", relief="flat",
                     bg="#F3F7F6", fg=TEXT, highlightthickness=2,
                     highlightbackground="#D5E3E0", highlightcolor=MAIN)
    entry.pack(fill="x", ipady=6, pady=(4, 14))
    return entry


root = tk.Tk()
root.title("حاسبة الوزن المثالي")
root.geometry("400x540")
root.resizable(False, False)
root.configure(bg=BG)

card = tk.Frame(root, bg=CARD, padx=30, pady=24)
card.pack(fill="both", expand=True, padx=20, pady=20)

tk.Label(card, text="حاسبة الوزن المثالي", font=(FONT, 20, "bold"),
         bg=CARD, fg=TEXT).pack(pady=(0, 20))

height_entry = make_entry(card, "الطول (سم)")
weight_entry = make_entry(card, "الوزن (كجم)")

tk.Button(card, text="احسب", command=calculate, font=(FONT, 13, "bold"),
          bg=MAIN, fg="white", activebackground="#115E59",
          activeforeground="white", relief="flat", cursor="hand2").pack(fill="x", ipady=5)

status_label = tk.Label(card, font=(FONT, 22, "bold"), bg=CARD)
status_label.pack(pady=(20, 4))
bmi_label = tk.Label(card, font=(FONT, 12), bg=CARD, fg=TEXT)
bmi_label.pack()
advice_label = tk.Label(card, font=(FONT, 11), bg=CARD, fg=MUTED, justify="center")
advice_label.pack(pady=6)

tk.Label(card, text="للبالغين فقط (18 سنة فأكثر)، ولا تناسب الحوامل",
         font=(FONT, 9), bg=CARD, fg=MUTED).pack(side="bottom")

root.bind("<Return>", calculate)
height_entry.focus()
root.mainloop()