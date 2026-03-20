import pandas as pd

def analyze_excel():
    file_path = r'd:\Antigravity\crm\DANH SÁCH HỌC VIÊN.xlsx'
    excel = pd.ExcelFile(file_path)
    
    for sheet in excel.sheet_names:
        print(f"\n--- Analyzing Sheet: {sheet} ---")
        # Read first 20 rows to find headers
        try:
            df = excel.parse(sheet, nrows=50) # Increased to 50
            
            # Print all headers and some rows to find 'Lớp học gốc'
            # Look for these terms in all cells
            found = False
            for r_idx, row in df.iterrows():
                for c_idx, val in enumerate(row):
                    s_val = str(val)
                    if 'Lớp học gốc' in s_val or 'Lớp học hiện tại' in s_val or 'Khóa học' in s_val:
                        print(f"Potential Header/Term found at Row {r_idx}, Col {c_idx}: {val}")
                        found = True
            
            if not found:
                # If no keywords found, print the first few rows to inspect
                print("No keywords found. First 10 rows:")
                print(df.head(10).to_string())
                
        except Exception as e:
            print(f"Error reading sheet {sheet}: {e}")

if __name__ == '__main__':
    analyze_excel()
