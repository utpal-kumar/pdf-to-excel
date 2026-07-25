import os
import logging
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pdf_to_excel import convert_pdf_to_excel

logger = logging.getLogger(__name__)


class PDFToExcelApp:
    def __init__(self, root):
        self.root = root
        self.root.title('PDF to Excel Converter')
        self.root.geometry('650x380')
        self.root.resizable(False, False)
        self.pdf_path = None
        self._build_ui()

    def _build_ui(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Title.TLabel', font=('Helvetica', 14, 'bold'))
        style.configure('TButton', padding=6)
        style.configure('Success.TLabel', foreground='#2E7D32')
        style.configure('Error.TLabel', foreground='#C62828')

        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main_frame, text='PDF to Excel Converter', style='Title.TLabel').pack(pady=(0, 15))

        form_frame = ttk.LabelFrame(main_frame, text=' Conversion Settings ', padding=10)
        form_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(form_frame, text='PDF File:').grid(row=0, column=0, sticky='w', pady=5)
        self.input_var = tk.StringVar(value='No file selected')
        input_entry = ttk.Entry(form_frame, textvariable=self.input_var, width=55, state='readonly')
        input_entry.grid(row=0, column=1, sticky='ew', padx=(5, 5))
        ttk.Button(form_frame, text='Browse...', command=self._browse_pdf).grid(row=0, column=2, padx=(0, 5))
        form_frame.columnconfigure(1, weight=1)

        ttk.Label(form_frame, text='Output File:').grid(row=1, column=0, sticky='w', pady=5)
        self.output_var = tk.StringVar(value='')
        output_entry = ttk.Entry(form_frame, textvariable=self.output_var, width=55, state='readonly')
        output_entry.grid(row=1, column=1, sticky='ew', padx=(5, 5))
        ttk.Button(form_frame, text='Browse...', command=self._browse_output).grid(row=1, column=2, padx=(0, 5))

        ttk.Separator(main_frame, orient='horizontal').pack(fill=tk.X, pady=10)

        self.status_var = tk.StringVar(value='Ready')
        self.status_label = ttk.Label(main_frame, textvariable=self.status_var)
        self.status_label.pack(anchor='w', pady=(0, 5))

        self.progress_var = tk.DoubleVar(value=0)
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var, maximum=100, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=(0, 5))

        self.progress_text_var = tk.StringVar(value='')
        ttk.Label(main_frame, textvariable=self.progress_text_var).pack(anchor='w', pady=(0, 10))

        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack()
        ttk.Button(btn_frame, text='Convert', command=self._convert, width=15).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text='Clear', command=self._clear, width=15).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text='Exit', command=self.root.quit, width=10).pack(side=tk.LEFT, padx=5)

    def _browse_pdf(self):
        path = filedialog.askopenfilename(
            title='Select PDF File',
            filetypes=[('PDF Files', '*.pdf'), ('All Files', '*.*')],
            initialdir=os.path.join(os.path.dirname(os.path.abspath(__file__)), 'SourcePath')
        )
        if path:
            self.pdf_path = path
            self.input_var.set(path)
            self._set_output_default(path)
            self.status_var.set(f'Selected: {os.path.basename(path)}')
            self.progress_var.set(0)
            self.progress_text_var.set('')
            self.status_label.configure(style='')

    def _browse_output(self):
        pdf_dir = os.path.dirname(self.pdf_path) if self.pdf_path else os.path.dirname(os.path.abspath(__file__))
        path = filedialog.asksaveasfilename(
            title='Save Excel File As',
            defaultextension='.xlsx',
            filetypes=[('Excel Files', '*.xlsx'), ('All Files', '*.*')],
            initialdir=pdf_dir
        )
        if path:
            self.output_var.set(path)

    def _set_output_default(self, pdf_path):
        base = os.path.splitext(pdf_path)[0]
        self.output_var.set(f'{base}.xlsx')

    def _clear(self):
        self.pdf_path = None
        self.input_var.set('No file selected')
        self.output_var.set('')
        self.status_var.set('Ready')
        self.progress_var.set(0)
        self.progress_text_var.set('')
        self.status_label.configure(style='')

    def _convert(self):
        if not self.pdf_path or not os.path.exists(self.pdf_path):
            messagebox.showerror('Error', 'Please select a valid PDF file first.')
            return

        output_path = self.output_var.get()
        if not output_path:
            self._browse_output()
            output_path = self.output_var.get()
        if not output_path:
            return

        self.status_var.set('Converting...')
        self.status_label.configure(style='')
        self.progress_var.set(0)
        self.progress_text_var.set('Reading PDF...')
        self.root.update_idletasks()

        try:
            self.progress_var.set(30)
            self.root.update_idletasks()
            convert_pdf_to_excel(self.pdf_path, output_path)
            self.progress_var.set(100)
            self.progress_text_var.set('Conversion complete!')
            self.status_var.set(f'Saved to: {output_path}')
            self.status_label.configure(style='Success.TLabel')
            messagebox.showinfo('Success', f'PDF converted successfully!\nSaved to:\n{output_path}')
        except Exception as e:
            self.progress_var.set(0)
            self.progress_text_var.set('')
            self.status_var.set('Conversion failed.')
            self.status_label.configure(style='Error.TLabel')
            logger.exception('Conversion failed')
            messagebox.showerror('Error', f'Conversion failed:\n{str(e)}')
        finally:
            self.root.update_idletasks()


def main():
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    root = tk.Tk()
    app = PDFToExcelApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()