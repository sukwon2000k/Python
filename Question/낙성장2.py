# 엑셀 파일 읽기 + 표/그래프 보기 프로그램 (Python)

# ```python
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk

import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

class ExcelViewer:
    def __init__(self, root):
        self.root = root
        self.root.title("엑셀 뷰어")
        self.root.geometry("1000x650")

        self.df = None

        # 상단 프레임
        top_frame = tk.Frame(root)
        top_frame.pack(fill="x", pady=10)

        # 파일 열기 버튼
        open_button = tk.Button(
            top_frame,
            text="엑셀 파일 열기",
            font=("맑은 고딕", 11),
            command=self.open_excel
        )
        open_button.pack(side="left", padx=5)

        # X축 선택
        self.x_combo = ttk.Combobox(top_frame, state="readonly", width=20)
        self.x_combo.pack(side="left", padx=5)

        # Y축 선택
        self.y_combo = ttk.Combobox(top_frame, state="readonly", width=20)
        self.y_combo.pack(side="left", padx=5)

        # 그래프 종류
        self.graph_type = ttk.Combobox(
            top_frame,
            values=["bar", "line"],
            state="readonly",
            width=10
        )
        self.graph_type.set("bar")
        self.graph_type.pack(side="left", padx=5)

        # 그래프 버튼
        graph_button = tk.Button(
            top_frame,
            text="그래프 보기",
            command=self.show_graph
        )
        graph_button.pack(side="left", padx=5)

        # 표 영역
        self.tree = ttk.Treeview(root)
        self.tree.pack(fill="both", expand=True)

        # 스크롤바
        scrollbar_y = ttk.Scrollbar(root, orient="vertical", command=self.tree.yview)
        scrollbar_y.pack(side="right", fill="y")

        scrollbar_x = ttk.Scrollbar(root, orient="horizontal", command=self.tree.xview)
        scrollbar_x.pack(side="bottom", fill="x")

        self.tree.configure(yscrollcommand=scrollbar_y.set)
        self.tree.configure(xscrollcommand=scrollbar_x.set)

    def open_excel(self):
        file_path = filedialog.askopenfilename(
            title="엑셀 파일 선택",
            filetypes=[
                ("Excel files", "*.xlsx *.xls"),
                ("All files", "*.*")
            ]
        )

        if not file_path:
            return

        try:
            self.df = pd.read_excel(file_path)
            self.show_dataframe(self.df)

            columns = list(self.df.columns)
            self.x_combo["values"] = columns
            self.y_combo["values"] = columns

            if len(columns) >= 2:
                self.x_combo.current(0)
                self.y_combo.current(1)

        except Exception as e:
            messagebox.showerror("오류", f"파일 읽기 실패:\n{e}")

    def show_dataframe(self, df):
        self.tree.delete(*self.tree.get_children())

        self.tree["columns"] = list(df.columns)
        self.tree["show"] = "headings"

        for col in df.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        for _, row in df.iterrows():
            self.tree.insert("", "end", values=list(row))

    def show_graph(self):
        if self.df is None:
            messagebox.showwarning("경고", "먼저 엑셀 파일을 열어주세요")
            return

        x_col = self.x_combo.get()
        y_col = self.y_combo.get()
        graph_type = self.graph_type.get()

        if not x_col or not y_col:
            messagebox.showwarning("경고", "컬럼을 선택해주세요")
            return

        try:
            plt.figure(figsize=(10, 5))

            if graph_type == "bar":
                plt.bar(self.df[x_col], self.df[y_col])

            elif graph_type == "line":
                plt.plot(self.df[x_col], self.df[y_col])

            plt.xlabel(x_col)
            plt.ylabel(y_col)
            plt.title(f"{y_col} 그래프")
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.show()
            print("그래프 출력 완료")

        except Exception as e:
            messagebox.showerror("오류", f"그래프 생성 실패:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ExcelViewer(root)
    root.mainloop()
# ```

# 설치 방법

# ```bash
# pip install pandas openpyxl matplotlib
# ```

# # 실행 방법

# ```bash
# python 파일이름.py
# ```

# # 기능

# * .xlsx / .xls 파일 열기
# * 표 형태로 데이터 보기
# * X축 / Y축 컬럼 선택
# * 막대 그래프(bar)
# * 선 그래프(line)
# * 스크롤 가능
# * 컬럼 자동 표시

# # 사용 방법

# 1. 엑셀 파일 열기
# 2. X축 컬럼 선택
# 3. Y축 컬럼 선택
# 4. 그래프 종류 선택
# 5. 그래프 보기 버튼 클릭

# # 추천

# VSCode에서 실행하면 편함.
