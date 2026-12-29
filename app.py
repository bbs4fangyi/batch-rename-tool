"""批量文件重命名小工具（纯本地运行，不联网）。"""
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from rename_core import apply_plan, build_plan, list_files, undo_rename


class BatchRenameApp:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("批量重命名小工具（本地离线版）")
        self.root.geometry("960x600")

        self.folder_var = tk.StringVar(value="")
        self.prefix_var = tk.StringVar(value="")
        self.suffix_var = tk.StringVar(value="")
        self.find_var = tk.StringVar(value="")
        self.replace_var = tk.StringVar(value="")
        self.num_var = tk.BooleanVar(value=False)
        self.start_var = tk.StringVar(value="1")
        self.status_var = tk.StringVar(value="请先选择文件夹")

        self.plan = []
        self.last_done = []

        self._build_ui()

    def _build_ui(self) -> None:
        top = tk.Frame(self.root, pady=8)
        top.pack(fill=tk.X, padx=10)
        tk.Button(top, text="选择文件夹", command=self.pick_folder).pack(side=tk.LEFT)
        tk.Entry(top, textvariable=self.folder_var, width=80).pack(side=tk.LEFT, padx=8)

        rules = tk.LabelFrame(self.root, text="命名规则", padx=10, pady=8)
        rules.pack(fill=tk.X, padx=10)
        for col, (label, var) in enumerate([
            ("加前缀", self.prefix_var), ("加后缀(扩展名前)", self.suffix_var),
            ("查找文字", self.find_var), ("替换为", self.replace_var),
        ]):
            tk.Label(rules, text=label).grid(row=0, column=col * 2, sticky="w")
            tk.Entry(rules, textvariable=var, width=14).grid(row=0, column=col * 2 + 1, padx=6)
            var.trace_add("write", lambda *_: self.refresh_preview())

        tk.Checkbutton(rules, text="自动编号", variable=self.num_var,
                       command=self.refresh_preview).grid(row=1, column=0, sticky="w", pady=6)
        tk.Label(rules, text="起始号").grid(row=1, column=2, sticky="e")
        tk.Entry(rules, textvariable=self.start_var, width=6).grid(row=1, column=3, sticky="w")
        self.start_var.trace_add("write", lambda *_: self.refresh_preview())

        cols = ("old", "new")
        self.tree = ttk.Treeview(self.root, columns=cols, show="headings", height=16)
        self.tree.heading("old", text="原文件名")
        self.tree.heading("new", text="修改后文件名（预览）")
        self.tree.column("old", width=460)
        self.tree.column("new", width=460)
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)

        bottom = tk.Frame(self.root, pady=8)
        bottom.pack(fill=tk.X, padx=10)
        tk.Button(bottom, text="执行重命名", bg="#2b6cb0", fg="white",
                  command=self.do_rename).pack(side=tk.LEFT, padx=5)
        tk.Button(bottom, text="撤销上次改名", command=self.do_undo).pack(side=tk.LEFT, padx=5)
        tk.Label(bottom, textvariable=self.status_var).pack(side=tk.LEFT, padx=20)

    def pick_folder(self) -> None:
        folder = filedialog.askdirectory()
        if folder:
            self.folder_var.set(folder)
            self.refresh_preview()

    def refresh_preview(self) -> None:
        for row in self.tree.get_children():
            self.tree.delete(row)
        folder = self.folder_var.get()
        if not folder:
            return
        try:
            start_num = int(self.start_var.get()) if self.num_var.get() else None
            self.plan = build_plan(
                list_files(folder),
                prefix=self.prefix_var.get(),
                suffix=self.suffix_var.get(),
                find=self.find_var.get(),
                replace=self.replace_var.get(),
                start_num=start_num,
            )
        except Exception as exc:  # noqa: BLE001 - 界面提示
            self.status_var.set(f"规则有误：{exc}")
            return
        for item in self.plan:
            self.tree.insert("", tk.END, values=(item.src.name, item.dst.name))
        changed = sum(1 for i in self.plan if i.changed)
        self.status_var.set(f"共 {len(self.plan)} 个文件，其中 {changed} 个会改名")

    def do_rename(self) -> None:
        changed = [i for i in self.plan if i.changed]
        if not changed:
            messagebox.showinfo("提示", "没有需要改名的文件")
            return
        self.last_done = apply_plan(self.plan)
        self.status_var.set(f"已完成 {len(self.last_done)} 个改名，可点「撤销上次改名」恢复")
        self.refresh_preview()

    def do_undo(self) -> None:
        n = undo_rename(self.last_done)
        self.last_done = []
        self.status_var.set(f"已撤销恢复 {n} 个文件")
        self.refresh_preview()

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    BatchRenameApp().run()
