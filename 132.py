import tkinter as tk
from tkinter import messagebox

# بيانات الطبقات
layers = [
    {
        "name": "التروبوسفير",
        "desc": "أقرب طبقة للأرض، تحدث فيها معظم الظواهر الجوية وتحتوي على معظم بخار الماء.",
        "color": "#A3CEF1"
    },
    {
        "name": "الستراتوسفير",
        "desc": "تحتوي على طبقة الأوزون التي تحمي الأرض من الأشعة فوق البنفسجية الضارة.",
        "color": "#5390D9"
    },
    {
        "name": "الميزوسفير",
        "desc": "طبقة تحترق فيها معظم الشهب القادمة من الفضاء.",
        "color": "#6930C3"
    },
    {
        "name": "الثرموسفير",
        "desc": "طبقة عالية جداً، تحدث فيها ظاهرة الشفق القطبي.",
        "color": "#5E60CE"
    },
    {
        "name": "الإكسوسفير",
        "desc": "أبعد طبقة عن الأرض، تندمج تدريجياً مع الفضاء الخارجي.",
        "color": "#22223B"
    }
]

# بيانات الامتحان
quiz = [
    {
        "q": "أي من التالي يسبب تلوث الغلاف الجوي؟",
        "choices": ["حرق الوقود", "زراعة الأشجار", "استخدام الطاقة الشمسية"],
        "answer": "حرق الوقود"
    },
    {
        "q": "أي من التالي يساعد في تقليل التلوث؟",
        "choices": ["إعادة التدوير", "حرق النفايات", "زيادة المصانع"],
        "answer": "إعادة التدوير"
    },
    {
        "q": "أي من التالي يضر طبقة الأوزون؟",
        "choices": ["استخدام مركبات الكلوروفلوروكربون", "زراعة النباتات", "المشي بدلاً من السيارة"],
        "answer": "استخدام مركبات الكلوروفلوروكربون"
    }
]

class AtmosphereApp:
    def __init__(self, root):
        self.root = root
        self.root.title("تطبيق تعليمي عن تلوث الغلاف الجوي")
        self.root.geometry("600x500")
        self.root.configure(bg="#222831")
        self.current_layer = 0
        self.quiz_index = 0
        self.score = 0
        self.main_screen()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def main_screen(self):
        self.clear()
        tk.Label(self.root, text="مشروع تعليمي عن تلوث الغلاف الجوي", font=("Arial", 22, "bold"),
                 fg="#FFD369", bg="#222831").pack(pady=30)
        tk.Label(self.root, text="من تصميم وبرمجة: ساجدة زروني", font=("Arial", 16),
                 fg="#EEEEEE", bg="#222831").pack(pady=10)
        tk.Button(self.root, text="ابدأ التعلم", font=("Arial", 16), bg="#FFD369", fg="#222831",
                  command=self.layers_screen).pack(pady=40)

    def layers_screen(self):
        self.clear()
        layer = layers[self.current_layer]
        tk.Label(self.root, text="طبقات الغلاف الجوي", font=("Arial", 20, "bold"),
                 fg="#FFD369", bg="#222831").pack(pady=10)
        # رسم توضيحي للطبقات
        canvas = tk.Canvas(self.root, width=400, height=180, bg="#222831", highlightthickness=0)
        canvas.pack(pady=5)
        # رسم كل الطبقات كدوائر متداخلة
        center_x, center_y = 200, 90
        radius = 80
        for i, lyr in enumerate(reversed(layers)):
            color = lyr["color"]
            canvas.create_oval(center_x-radius-20*i, center_y-radius-20*i,
                               center_x+radius+20*i, center_y+radius+20*i,
                               fill=color, outline="")
            # اسم الطبقة الحالية في المنتصف
            if len(layers)-1-i == self.current_layer:
                canvas.create_text(center_x, center_y, text=layer["name"], font=("Arial", 18, "bold"), fill="#222831")
        # شرح الطبقة
        tk.Label(self.root, text=layer["name"], font=("Arial", 18, "bold"),
                 fg="#00ADB5", bg="#222831").pack(pady=5)
        tk.Label(self.root, text=layer["desc"], font=("Arial", 15),
                 fg="#EEEEEE", bg="#222831", wraplength=500, justify="center").pack(pady=5)
        nav_frame = tk.Frame(self.root, bg="#222831")
        nav_frame.pack(pady=10)
        if self.current_layer > 0:
            tk.Button(nav_frame, text="السابق", font=("Arial", 14), bg="#FFD369", fg="#222831",
                      command=self.prev_layer).pack(side="left", padx=10)
        if self.current_layer < len(layers) - 1:
            tk.Button(nav_frame, text="التالي", font=("Arial", 14), bg="#FFD369", fg="#222831",
                      command=self.next_layer).pack(side="left", padx=10)
        else:
            tk.Button(self.root, text="ابدأ الامتحان", font=("Arial", 16), bg="#FFD369", fg="#222831",
                      command=self.quiz_screen).pack(pady=20)
        tk.Button(self.root, text="عودة للرئيسية", font=("Arial", 12), bg="#393E46", fg="#FFD369",
                  command=self.main_screen).pack(side="bottom", pady=10)

    def prev_layer(self):
        self.current_layer -= 1
        self.layers_screen()

    def next_layer(self):
        self.current_layer += 1
        self.layers_screen()

    def quiz_screen(self):
        self.clear()
        if self.quiz_index < len(quiz):
            q = quiz[self.quiz_index]
            tk.Label(self.root, text=f"السؤال {self.quiz_index+1} من {len(quiz)}", font=("Arial", 16, "bold"),
                     fg="#FFD369", bg="#222831").pack(pady=10)
            tk.Label(self.root, text=q["q"], font=("Arial", 16),
                     fg="#EEEEEE", bg="#222831", wraplength=500, justify="center").pack(pady=20)
            for choice in q["choices"]:
                tk.Button(self.root, text=choice, font=("Arial", 14), width=30,
                          bg="#00ADB5", fg="#222831",
                          command=lambda c=choice: self.check_answer(c)).pack(pady=5)
        else:
            self.show_result()

    def check_answer(self, selected):
        correct = quiz[self.quiz_index]["answer"]
        if selected == correct:
            self.score += 1
            messagebox.showinfo("إجابة صحيحة", "أحسنت! إجابة صحيحة.")
        else:
            messagebox.showerror("إجابة خاطئة", f"الإجابة الصحيحة هي: {correct}")
        self.quiz_index += 1
        self.quiz_screen()

    def show_result(self):
        self.clear()
        tk.Label(self.root, text="نتيجة الامتحان", font=("Arial", 20, "bold"),
                 fg="#FFD369", bg="#222831").pack(pady=30)
        tk.Label(self.root, text=f"درجتك: {self.score} من {len(quiz)}", font=("Arial", 18),
                 fg="#EEEEEE", bg="#222831").pack(pady=10)
        msg = "ممتاز!" if self.score == len(quiz) else "حاول مرة أخرى!"
        tk.Label(self.root, text=msg, font=("Arial", 16, "bold"),
                 fg="#00ADB5", bg="#222831").pack(pady=10)
        tk.Button(self.root, text="عودة للرئيسية", font=("Arial", 14), bg="#FFD369", fg="#222831",
                  command=self.restart).pack(pady=30)

    def restart(self):
        self.current_layer = 0
        self.quiz_index = 0
        self.score = 0
        self.main_screen()

if __name__ == "__main__":
    root = tk.Tk()
    app = AtmosphereApp(root)
    root.mainloop()