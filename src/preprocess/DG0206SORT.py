import pandas as pd
def read_csv_to_obj(file_path):
    try:
        df = pd.read_csv(file_path)
        return df         
    except Exception as e:
        print(f"Error reading the CSV file: {e}")
        return None
    
file_path = 'DG0206 (1).csv'
data_obj = read_csv_to_obj(file_path)
#print(data_obj)
datas_df = data_obj.sort_values(["COURSECODE", "ROWSEQ"])
datas_df.to_csv('DG0206 (1).csv', index=False)