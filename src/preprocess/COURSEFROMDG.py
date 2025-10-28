import pandas as pd

def read_csv_to_obj(file_path, selected_columns):
    try:
        df = pd.read_csv(file_path)         
    except Exception as e:
        print(f"Error reading the CSV file: {e}")
        return None 
       
    try:
        df_selected = df[selected_columns]
    except KeyError as e:
        print(f"Error: Column '{e.args[0]}' not found in the CSV.")
        return None    
    df_no_duplicates = df_selected.drop_duplicates(subset=['COURSECODE', 'TEACHTYPE'])

    return df_no_duplicates

# Example usage
file_path = 'DG0206 (1).csv'
selected_columns = ['COURSECODE', 'COURSENAME', 'TEACHTYPE', 'LECTURECREDIT', 'NONLECTURECREDIT', 'TOTALCREDIT']
datas = {}
 
data_obj = read_csv_to_obj(file_path, selected_columns) 
 
#Format data for 2 type course
merged_df = (
    data_obj.groupby(["COURSECODE", "COURSENAME"])
    .agg({
        "TEACHTYPE": lambda x: "+".join(x),
        "LECTURECREDIT": "first",
        "NONLECTURECREDIT": "first", 
        "TOTALCREDIT": "first"
    })
    .reset_index()
)
datas_df = merged_df.sort_values(by='COURSECODE')
datas_df.to_csv('CourseDataFromDG.csv', index=False)

 