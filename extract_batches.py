import pandas as pd

def extract_unique_batches():
    file_path = r'd:\Antigravity\crm\DANH SÁCH HỌC VIÊN.xlsx'
    excel = pd.ExcelFile(file_path)
    
    all_batches = set()
    
    # Sheet: Tư duy
    df_tuduy = excel.parse('Tư duy', header=1)
    if 'LỚP HỌC HIỆN TẠI' in df_tuduy.columns:
        batches = df_tuduy['LỚP HỌC HIỆN TẠI'].dropna().unique()
        print(f"Batches in 'Tư duy': {batches}")
        all_batches.update(batches)
    
    # Sheet: Danh sách tổng (không có Tư duy
    # Need to be careful with header
    df_tong = excel.parse('Danh sách tổng (không có Tư duy', header=1)
    # The second column usually contains the batch name based on previous analysis
    # Let's check columns
    print(f"Columns in 'Danh sách tổng': {df_tong.columns.tolist()}")
    # It might be 'Unnamed: 2' or similar if header=1 didn't catch it
    col_name = df_tong.columns[2]
    batches = df_tong[col_name].dropna().unique()
    print(f"Batches in 'Danh sách tổng' (Column {col_name}): {batches}")
    all_batches.update(batches)

    print("\n--- ALL UNIQUE BATCHES ---")
    for b in sorted(list(all_batches)):
        print(b)

if __name__ == '__main__':
    extract_unique_batches()
