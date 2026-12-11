import tkinter as tk
from tkinter import ttk, messagebox

from queries import (
    get_categories,
    get_all_recipes,
    get_recipes_by_category,
    search_recipes_by_ingredient,
    get_recipe_details,
    calculate_recipe_calories,
)

# ===== ЦВЕТА И ШРИФТЫ (меняются в одном месте) =====
BG = "#F4F6F8"        # фон окна
CARD = "#FFFFFF"      # панели
ACCENT = "#2E7D32"    # зелёный (кнопки)
ACCENT_HOVER = "#1B5E20"
TEXT = "#212121"
MUTED = "#6B7280"
BORDER = "#E5E7EB"

FONT_TITLE = ("Segoe UI", 15, "bold")
FONT_HEADER = ("Segoe UI", 11, "bold")
FONT_BASE = ("Segoe UI", 10)


class CanteenApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Справочник рецептов — Меню столовой")
        self.geometry("960x600")
        self.minsize(860, 520)
        self.configure(bg=BG)

        self._styles()
        self._header()
        self._body()
        self._status()

        self.show_all()

    # ---------- оформление ----------
    def _styles(self):
        s = ttk.Style(self)
        try:
            s.theme_use("clam")
        except tk.TclError:
            pass

        s.configure("TFrame", background=BG)
        s.configure("Card.TFrame", background=CARD)
        s.configure("TLabel", background=BG, foreground=TEXT, font=FONT_BASE)
        s.configure("Card.TLabel", background=CARD, foreground=TEXT, font=FONT_BASE)
        s.configure("Muted.TLabel", background=CARD, foreground=MUTED, font=FONT_BASE)
        s.configure("Title.TLabel", background=BG, foreground=TEXT, font=FONT_TITLE)
        s.configure("Header.TLabel", background=CARD, foreground=TEXT, font=FONT_HEADER)

        s.configure("Accent.TButton", background=ACCENT, foreground="white",
                    font=FONT_BASE, padding=(10, 6), borderwidth=0)
        s.map("Accent.TButton", background=[("active", ACCENT_HOVER)])

        s.configure("TEntry", padding=6, font=FONT_BASE)
        s.configure("TCombobox", padding=4, font=FONT_BASE)

        s.configure("Treeview", background=CARD, fieldbackground=CARD,
                    foreground=TEXT, rowheight=26, font=FONT_BASE, borderwidth=0)
        s.configure("Treeview.Heading", background="#E8F5E9", foreground=TEXT,
                    font=FONT_HEADER, relief="flat", padding=5)
        s.map("Treeview", background=[("selected", ACCENT)],
              foreground=[("selected", "white")])

    # ---------- шапка ----------
    def _header(self):
        h = ttk.Frame(self, padding=(18, 12, 18, 4))
        h.pack(fill=tk.X)
        ttk.Label(h, text="🍲  Справочник рецептов", style="Title.TLabel").pack(side=tk.LEFT)
        ttk.Label(h, text="Меню столовой", style="TLabel",
                  foreground=MUTED).pack(side=tk.RIGHT)

    # ---------- основная часть ----------
    def _body(self):
        body = ttk.Frame(self, padding=(18, 8, 18, 8))
        body.pack(fill=tk.BOTH, expand=True)

        # --- левая панель ---
        left = ttk.Frame(body, style="Card.TFrame", padding=14)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))

        ttk.Label(left, text="Фильтры", style="Header.TLabel").pack(anchor="w", pady=(0, 8))

        ttk.Label(left, text="Категория", style="Muted.TLabel").pack(anchor="w")
        self.category_var = tk.StringVar()
        self.category_cb = ttk.Combobox(left, textvariable=self.category_var,
                                        state="readonly", width=24)
        self.category_cb.pack(pady=(4, 8))
        self.load_categories()

        ttk.Button(left, text="Показать по категории", style="Accent.TButton",
                   command=self.show_by_category).pack(fill=tk.X, pady=2)

        ttk.Separator(left, orient="horizontal").pack(fill=tk.X, pady=12)

        ttk.Label(left, text="Поиск по ингредиенту", style="Muted.TLabel").pack(anchor="w")
        self.ingredient_entry = ttk.Entry(left, width=26)
        self.ingredient_entry.pack(pady=(4, 6))
        self.ingredient_entry.bind("<Return>", lambda e: self.search_by_ingredient())
        ttk.Button(left, text="Найти", style="Accent.TButton",
                   command=self.search_by_ingredient).pack(fill=tk.X, pady=2)

        ttk.Separator(left, orient="horizontal").pack(fill=tk.X, pady=12)

        ttk.Button(left, text="Показать все рецепты", style="Accent.TButton",
                   command=self.show_all).pack(fill=tk.X, pady=2)
        ttk.Button(left, text="Детали и калории", style="Accent.TButton",
                   command=self.show_details).pack(fill=tk.X, pady=2)

        # --- правая панель ---
        right = ttk.Frame(body, style="Card.TFrame", padding=14)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        ttk.Label(right, text="Рецепты", style="Header.TLabel").pack(anchor="w", pady=(0, 6))

        wrap = ttk.Frame(right, style="Card.TFrame")
        wrap.pack(fill=tk.BOTH, expand=True)

        cols = ("id", "name", "category", "description")
        self.tree = ttk.Treeview(wrap, columns=cols, show="headings", height=10)
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Название")
        self.tree.heading("category", text="Категория")
        self.tree.heading("description", text="Описание")
        self.tree.column("id", width=45, anchor="center", stretch=False)
        self.tree.column("name", width=200)
        self.tree.column("category", width=120, stretch=False)
        self.tree.column("description", width=300)

        self.tree.tag_configure("odd", background="#FAFAFA")
        self.tree.tag_configure("even", background="#FFFFFF")

        sb = ttk.Scrollbar(wrap, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind("<Double-1>", lambda e: self.show_details())

        ttk.Label(right, text="Детали рецепта", style="Header.TLabel").pack(
            anchor="w", pady=(10, 4))
        self.details = tk.Text(right, height=8, wrap="word", font=FONT_BASE,
                               bg="#FAFAFA", fg=TEXT, relief="flat",
                               padx=8, pady=6, highlightthickness=1,
                               highlightbackground=BORDER)
        self.details.pack(fill=tk.BOTH, expand=False)
        self.details.insert("1.0", "Выберите рецепт и нажмите «Детали и калории».")
        self.details.configure(state="disabled")

    # ---------- статус ----------
    def _status(self):
        self.status_var = tk.StringVar(value="Готово")
        tk.Label(self, textvariable=self.status_var, bg="#E8F5E9", fg=TEXT,
                 font=("Segoe UI", 9), anchor="w", padx=14, pady=5
                 ).pack(side=tk.BOTTOM, fill=tk.X)

    # ---------- логика ----------
    def load_categories(self):
        try:
            cats = get_categories()
        except Exception as e:
            messagebox.showerror("Ошибка БД", f"Не удалось получить категории:\n{e}")
            return
        self.category_cb["values"] = [f"{c['id']} — {c['name']}" for c in cats]
        if cats:
            self.category_cb.current(0)

    def clear_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

    def fill_table(self, recipes):
        self.clear_table()
        for i, r in enumerate(recipes):
            tag = "even" if i % 2 == 0 else "odd"
            self.tree.insert("", "end", values=(
                r["id"], r["name"], r["category"], r.get("description") or ""
            ), tags=(tag,))
        self.status_var.set(f"Найдено рецептов: {len(recipes)}")

    def get_selected_id(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Подсказка", "Выберите рецепт в таблице.")
            return None
        return int(self.tree.item(sel[0], "values")[0])

    def show_all(self):
        try:
            self.fill_table(get_all_recipes())
        except Exception as e:
            messagebox.showerror("Ошибка БД", str(e))

    def show_by_category(self):
        value = self.category_var.get()
        if not value:
            return
        try:
            cid = int(value.split("—")[0].strip())
            self.fill_table(get_recipes_by_category(cid))
        except Exception as e:
            messagebox.showerror("Ошибка БД", str(e))

    def search_by_ingredient(self):
        name = self.ingredient_entry.get().strip()
        if not name:
            messagebox.showinfo("Подсказка", "Введите название ингредиента.")
            return
        try:
            self.fill_table(search_recipes_by_ingredient(name))
        except Exception as e:
            messagebox.showerror("Ошибка БД", str(e))

    def show_details(self):
        rid = self.get_selected_id()
        if rid is None:
            return
        try:
            recipe = get_recipe_details(rid)
            calories = calculate_recipe_calories(rid)
        except Exception as e:
            messagebox.showerror("Ошибка БД", str(e))
            return
        if not recipe:
            return

        self.details.configure(state="normal")
        self.details.delete("1.0", tk.END)
        self.details.insert(tk.END, f"{recipe['name']}\n", ("title",))
        self.details.insert(tk.END, f"{recipe['description'] or '—'}\n\n")
        self.details.insert(tk.END, "Ингредиенты:\n")
        for ing in recipe["ingredients"]:
            self.details.insert(
                tk.END,
                f"  • {ing['name']}: {ing['grams']} г "
                f"({ing['calories_per_100g']} ккал/100 г)\n"
            )
        self.details.insert(tk.END, f"\nКалорийность: {calories} ккал")
        self.details.tag_configure("title", font=("Segoe UI", 11, "bold"))
        self.details.configure(state="disabled")
        self.status_var.set(f"Выбран рецепт: {recipe['name']} · {calories} ккал")


if __name__ == "__main__":
    app = CanteenApp()
    app.mainloop()