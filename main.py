import tkinter as tk
from tkinter import filedialog, messagebox
from pypdf import PdfWriter


class PDFMergerGUI:
    def __init__(self, root):
        self.root = root
        root.title("PDF Merger")

        self.file_list = []

        frame = tk.Frame(root)
        frame.pack(padx=12, pady=12, fill="both", expand=True)

        self.listbox = tk.Listbox(frame, selectmode=tk.SINGLE, width=60)
        self.listbox.pack(side=tk.LEFT, fill="both", expand=True)

        btn_frame = tk.Frame(frame)
        btn_frame.pack(side=tk.LEFT, padx=8)

        tk.Button(btn_frame, text="Add PDFs", width=15, command=self.add_pdfs).pack(pady=4)
        tk.Button(btn_frame, text="Remove", width=15, command=self.remove_selected).pack(pady=4)
        tk.Button(btn_frame, text="Move Up", width=15, command=lambda: self.move_selected(-1)).pack(pady=4)
        tk.Button(btn_frame, text="Move Down", width=15, command=lambda: self.move_selected(1)).pack(pady=4)
        tk.Button(btn_frame, text="Select Output", width=15, command=self.select_output).pack(pady=12)
        tk.Button(btn_frame, text="Merge", width=15, command=self.merge).pack(pady=4)

        self.output_path = None

    def add_pdfs(self):
        paths = filedialog.askopenfilenames(title="Select PDF files", filetypes=[("PDF files","*.pdf")])
        if not paths:
            return
        for p in paths:
            if p not in self.file_list:
                self.file_list.append(p)
                self.listbox.insert(tk.END, p)

    def remove_selected(self):
        sel = self.listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        self.listbox.delete(idx)
        del self.file_list[idx]

    def move_selected(self, direction):
        sel = self.listbox.curselection()
        if not sel:
            return
        idx = sel[0]
        new_idx = idx + direction
        if new_idx < 0 or new_idx >= len(self.file_list):
            return
        self.file_list[idx], self.file_list[new_idx] = self.file_list[new_idx], self.file_list[idx]
        text = self.listbox.get(idx)
        self.listbox.delete(0, tk.END)
        for p in self.file_list:
            self.listbox.insert(tk.END, p)
        self.listbox.selection_set(new_idx)

    def select_output(self):
        path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files","*.pdf")], title="Save merged PDF as")
        if path:
            self.output_path = path
            messagebox.showinfo("Output Selected", f"Output will be saved to:\n{path}")

    def merge(self):
        if not self.file_list:
            messagebox.showwarning("No files", "Please add at least one PDF to merge.")
            return
        if not self.output_path:
            messagebox.showwarning("No output", "Please select an output filename first.")
            return
        try:
            merger = PdfWriter()
            for pdf in self.file_list:
                merger.append(pdf)
            merger.write(self.output_path)
            messagebox.showinfo("Success", f"Merged {len(self.file_list)} files to:\n{self.output_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to merge PDFs:\n{e}")


if __name__ == "__main__":
    root = tk.Tk()
    try:
        app = PDFMergerGUI(root)
        root.mainloop()
    except ModuleNotFoundError as e:
        message = "Required package missing: pypdf. Install with:\n\npip install pypdf"
        messagebox.showerror("Missing dependency", message)