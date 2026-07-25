import os
import logging
from pdfplumber import open as pdf_open
import pandas as pd

logger = logging.getLogger(__name__)


def extract_tables_from_pdf(pdf_path):
    tables = []
    with pdf_open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            extracted = page.extract_tables()
            if extracted:
                for table in extracted:
                    df = _table_to_dataframe(table, page_num)
                    if df is not None:
                        tables.append(df)
            else:
                text = page.extract_text()
                if text:
                    df = _parse_text_to_dataframe(text, page_num)
                    if df is not None:
                        tables.append(df)
    return tables


def _table_to_dataframe(table, page_num):
    if not table or len(table) < 2:
        return None
    headers = [h.strip() if h else '' for h in table[0]]
    rows = table[1:]
    valid_rows = [r for r in rows if r and any(c is not None and c.strip() for c in r)]
    if not valid_rows:
        return None
    max_cols = len(headers)
    cleaned_rows = []
    for row in valid_rows:
        cleaned = []
        for i in range(max_cols):
            if i < len(row) and row[i] is not None:
                cleaned.append(row[i].strip())
            else:
                cleaned.append('')
        cleaned_rows.append(cleaned)
    return pd.DataFrame(cleaned_rows, columns=headers[:max_cols])


def _parse_text_to_dataframe(text, page_num):
    lines = text.strip().split('\n')
    if len(lines) < 2:
        return None
    headers = lines[0].split()
    if not headers:
        return None
    rows = []
    for line in lines[1:]:
        parts = line.split()
        if len(parts) >= len(headers):
            rows.append(parts[:len(headers)])
    if not rows:
        return None
    return pd.DataFrame(rows, columns=headers)


def convert_to_excel(tables, output_path, sheet_name_prefix='Sheet'):
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        for i, df in enumerate(tables):
            name = f'{sheet_name_prefix}_{i + 1}' if len(tables) > 1 else 'Data'
            df.to_excel(writer, sheet_name=name, index=False)
    return output_path


def convert_pdf_to_excel(pdf_path, output_path):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f'PDF file not found: {pdf_path}')
    tables = extract_tables_from_pdf(pdf_path)
    if not tables:
        raise ValueError('No tables could be extracted from the PDF')
    convert_to_excel(tables, output_path)
    return output_path


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    import sys
    if len(sys.argv) < 3:
        print('Usage: python pdf_to_excel.py <input.pdf> <output.xlsx>')
        sys.exit(1)
    convert_pdf_to_excel(sys.argv[1], sys.argv[2])
    print(f'Converted {sys.argv[1]} -> {sys.argv[2]}')