import pandas as pd

def deep_search():
    file_path = r'd:\Antigravity\crm\DANH SÁCH HỌC VIÊN.xlsx'
    excel = pd.ExcelFile(file_path)
    
    for sheet in excel.sheet_names:
        print(f"\n--- Deep Search Sheet: {sheet} ---")
        df = excel.parse(sheet, nrows=50, header=None) # No header to catch everything
        for r_idx, row in df.iterrows():
            for c_idx, val in enumerate(row):
                s_val = str(val).lower()
                if 'gốc' in s_val or 'hiện tại' in s_val:
                    print(f"Found '{val}' at Row {r_idx}, Col {c_idx}")

if __name__ == '__main__':
    deep_search()
