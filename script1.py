import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class DepreciationCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Расчет годовой амортизации - Вариант 5")
        self.root.geometry("800x600")

        # Словарь с данными по основным средствам
        self.assets_data = {
            "комбайн": {"service_life": 10, "plan_rate": 25},
            "трактор": {"service_life": 8, "plan_rate": 20},
            "плуг": {"service_life": 5, "plan_rate": 15}
        }

        # Переменные для хранения данных
        self.selected_asset = tk.StringVar()
        self.balance_cost = tk.StringVar()
        self.service_life = tk.StringVar()
        self.depreciation_result = tk.StringVar()
        self.actual_depreciation_history = []
        self.plan_depreciation_history = []

        self.setup_ui()

    def setup_ui(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Заголовок
        title_label = ttk.Label(main_frame, text="Расчет годовой амортизации",
                                font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Выбор типа основного средства
        ttk.Label(main_frame, text="Тип основного средства:").grid(row=1, column=0, sticky=tk.W, pady=5)
        asset_combo = ttk.Combobox(main_frame, textvariable=self.selected_asset,
                                  values=list(self.assets_data.keys()), state="readonly")
        asset_combo.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))
        asset_combo.bind('<<ComboboxSelected>>', self.update_service_life)

        # Срок эксплуатации
        ttk.Label(main_frame, text="Срок эксплуатации (лет):").grid(row=2, column=0, sticky=tk.W, pady=5)
        service_life_label = ttk.Label(main_frame, textvariable=self.service_life)
        service_life_label.grid(row=2, column=1, sticky=tk.W, pady=5, padx=(10, 0))

        # Балансовая стоимость
        ttk.Label(main_frame, text="Балансовая стоимость (тыс. руб.):").grid(row=3, column=0, sticky=tk.W, pady=5)
        cost_entry = ttk.Entry(main_frame, textvariable=self.balance_cost)
        cost_entry.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5, padx=(10, 0))

        # Кнопка расчета
        calc_button = ttk.Button(main_frame, text="Рассчитать сумму амортизации",
                                command=self.calculate_depreciation)
        calc_button.grid(row=4, column=0, columnspan=2, pady=20)

        # Результат расчета
        ttk.Label(main_frame, text="Годовая амортизация:").grid(row=5, column=0, sticky=tk.W, pady=5)
        result_label = ttk.Label(main_frame, textvariable=self.depreciation_result,
                                font=("Arial", 10, "bold"))
        result_label.grid(row=5, column=1, sticky=tk.W, pady=5, padx=(10, 0))

        # Кнопка для отображения гистограммы
        chart_button = ttk.Button(main_frame, text="Амортизация",
                                 command=self.show_depreciation_chart)
        chart_button.grid(row=6, column=0, columnspan=2, pady=20)

        # Информация о нормах высева
        info_frame = ttk.LabelFrame(main_frame, text="Нормы высева (плановая амортизация)", padding="10")
        info_frame.grid(row=7, column=0, columnspan=2, pady=20, sticky=(tk.W, tk.E))

        # Таблица с нормами высева
        headers = ["Культура", "Норма высева"]
        for col, header in enumerate(headers):
            ttk.Label(info_frame, text=header, font=("Arial", 10, "bold")).grid(row=0, column=col, padx=10, pady=5)

        for row, (asset, data) in enumerate(self.assets_data.items(), start=1):
            ttk.Label(info_frame, text=asset.capitalize()).grid(row=row, column=0, padx=10, pady=2)
            ttk.Label(info_frame, text=data["plan_rate"]).grid(row=row, column=1, padx=10, pady=2)

        # Настройка растягивания
        main_frame.columnconfigure(1, weight=1)

    def update_service_life(self, event=None):
        """Обновление срока эксплуатации при выборе типа средства"""
        asset = self.selected_asset.get().lower()
        if asset in self.assets_data:
            self.service_life.set(str(self.assets_data[asset]["service_life"]))

    def calculate_depreciation(self):
        """Расчет годовой амортизации"""
        try:
            # Проверка ввода
            asset = self.selected_asset.get().lower()
            if not asset:
                messagebox.showwarning("Ошибка", "Выберите тип основного средства!")
                return

            if asset not in self.assets_data:
                messagebox.showwarning("Ошибка", "Неверный тип основного средства!")
                return

            # Получение данных
            service_life = self.assets_data[asset]["service_life"]
            balance_cost = float(self.balance_cost.get())

            if balance_cost <= 0:
                messagebox.showwarning("Ошибка", "Балансовая стоимость должна быть положительным числом!")
                return

            # Расчет амортизации
            depreciation = balance_cost / service_life

            # Сохранение для истории
            self.actual_depreciation_history.append({
                'asset': asset,
                'depreciation': depreciation,
                'balance_cost': balance_cost
            })

            # Плановая амортизация (на основе нормы высева)
            plan_depreciation = self.assets_data[asset]["plan_rate"] * balance_cost / 100
            self.plan_depreciation_history.append({
                'asset': asset,
                'depreciation': plan_depreciation,
                'balance_cost': balance_cost
            })

            # Вывод результата
            self.depreciation_result.set(f"{depreciation:.2f} тыс. руб./год")

        except ValueError:
            messagebox.showerror("Ошибка", "Введите корректную балансовую стоимость!")
        except ZeroDivisionError:
            messagebox.showerror("Ошибка", "Срок эксплуатации не может быть равен нулю!")

    def show_depreciation_chart(self):
        """Отображение гистограммы с фактической и плановой амортизацией"""
        if not self.actual_depreciation_history:
            messagebox.showinfo("Информация", "Сначала выполните расчет амортизации!")
            return

        # Создание нового окна для графика
        chart_window = tk.Toplevel(self.root)
        chart_window.title("Сравнение амортизации")
        chart_window.geometry("600x500")

        # Подготовка данных для графика
        assets = [item['asset'] for item in self.actual_depreciation_history]
        actual_depr = [item['depreciation'] for item in self.actual_depreciation_history]
        plan_depr = [item['depreciation'] for item in self.plan_depreciation_history]

        # Создание графика
        fig, ax = plt.subplots(figsize=(8, 6))

        x = range(len(assets))
        width = 0.35

        # Столбцы для фактической и плановой амортизации
        bars1 = ax.bar([i - width/2 for i in x], actual_depr, width,
                      label='Фактическая амортизация', color='skyblue')
        bars2 = ax.bar([i + width/2 for i in x], plan_depr, width,
                      label='Плановая амортизация', color='lightcoral')

        # Настройка графика
        ax.set_xlabel('Основные средства')
        ax.set_ylabel('Амортизация (тыс. руб.)')
        ax.set_title('Сравнение фактической и плановой амортизации')
        ax.set_xticks(x)
        ax.set_xticklabels([a.capitalize() for a in assets])
        ax.legend()

        # Добавление значений на столбцы
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.annotate(f'{height:.1f}',
                           xy=(bar.get_x() + bar.get_width() / 2, height),
                           xytext=(0, 3),  # 3 points vertical offset
                           textcoords="offset points",
                           ha='center', va='bottom', fontsize=8)

        plt.tight_layout()

        # Встраивание графика в окно tkinter
        canvas = FigureCanvasTkAgg(fig, chart_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Кнопка закрытия
        close_button = ttk.Button(chart_window, text="Закрыть",
                                 command=chart_window.destroy)
        close_button.pack(pady=10)

def main():
    root = tk.Tk()
    app = DepreciationCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
