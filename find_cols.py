import pandas as pd

def find_specific_columns():
    file_path = r'd:\Antigravity\crm\DANH SÁCH HỌC VIÊN.xlsx'
    excel = pd.ExcelFile(file_path)
    
    for sheet in excel.sheet_names:
        print(f"\n--- Searching Sheet: {sheet} ---")
        df = excel.parse(sheet, nrows=10) # Headers are usually in the first 10 rows
        for i, row in df.iterrows():
            row_vals = [str(x).strip() for x in row]
            if any('Lớp học gốc' in x for x in row_vals) or any('Lớp học hiện tại' in x for x in row_vals):
                print(f"Match in Row {i}: {row_vals}")

if __name__ == '__main__':
    find_specific_columns()
