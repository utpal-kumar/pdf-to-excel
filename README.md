# PDF to Excel Converter

A Python application for browsing PDF files and converting tabular data to Excel spreadsheets.

## Features

- GUI file browser for selecting PDF files
- Extracts tables from multi-page PDFs
- Outputs each page as a separate sheet in the Excel file
- Handles structured and unstructured PDF data

## Requirements

- Python 3.8+
- pdfplumber
- openpyxl
- pandas

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### GUI Mode

```bash
python main.py
```

A Tkinter window will open. Click **Browse PDF** to select a PDF file, then click **Convert to Excel** to choose the output location and convert.

### Command-Line Mode

```bash
python pdf_to_excel.py <input.pdf> <output.xlsx>
```

Example:

```bash
python pdf_to_excel.py SourcePath/sample_100_rows_data.pdf output.xlsx
```

## Project Structure

```
PdfToExcel/
├── main.py              # GUI entry point (Tkinter)
├── pdf_to_excel.py      # Core conversion logic
├── PDFtoExcel.spec      # PyInstaller spec file
├── requirements.txt     # Python dependencies
├── README.md            # This file
├── dist/                # Built executable output
│   └── PDFtoExcel.exe   # Standalone executable
└── SourcePath/          # Input directory for PDF files
    └── sample_100_rows_data.pdf
```

## Building the Executable

To create a standalone `.exe` file:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "PDFtoExcel" main.py
```

The executable will be generated in the `dist/` folder.

1. **pdfplumber** extracts tables from each PDF page
2. **pandas** structures the extracted data into DataFrames
3. **openpyxl** writes the DataFrames to an Excel workbook with one sheet per page