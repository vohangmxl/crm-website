import sys
import gc

def read_docx():
    try:
        import docx
        doc = docx.Document(r'd:\Antigravity\crm\ndung notebooklm.docx')
        print('--- DOCX CONTENT ---')
        fullText = []
        for para in doc.paragraphs:
            if para.text.strip():
                fullText.append(para.text)
        print('\n'.join(fullText)[:3000]) # First 3000 chars
        print('... (truncated)')
    except Exception as e:
        print('Failed to read docx:', e)

def read_excel():
    try:
        import pandas as pd
        print('\n--- EXCEL CONTENT ---')
        excel = pd.ExcelFile(r'd:\Antigravity\crm\DANH SÁCH HỌC VIÊN.xlsx')
        print('Excel Sheets:', excel.sheet_names)
        for sheet in excel.sheet_names:
            df = excel.parse(sheet, nrows=5) # Get first 5 rows to understand columns
            print(f'\nSheet: {sheet}')
            print('Columns:', list(df.columns))
            print(df.head())
    except Exception as e:
        print('Failed to read xlsx:', e)

if __name__ == '__main__':
    read_docx()
    read_excel()
