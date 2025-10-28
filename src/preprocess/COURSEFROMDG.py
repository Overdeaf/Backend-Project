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
 
# Sort the DataFrame by 'courseId'
# Convert the datas dictionary to a pandas DataFrame
#datas_df = pd.DataFrame.from_dict(datas, orient='index').reset_index().rename(columns = {'index':'courseId'})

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

"""data_obj = pd.DataFrame(data_obj).rename(columns={
    'COURSECODE':'courseId', 
    'COURSENAME':'courseTitle', 
    'TEACHTYPE':'courseType', 
    'LECTURECREDIT':'creditLect', 
    'NONLECTURECREDIT':'creditNonLect', 
    'TOTALCREDIT':'creditTotal'
    })"""

"""
if data_obj is not None:
    for i in range(len(data_obj)):
        course_code = data_obj["COURSECODE"][i]
        teach_type = data_obj["TEACHTYPE"][i]
        if(course_code in datas):                      
            if(datas[course_code]["courseType"] != teach_type):
                datas[course_code] = {} 
                datas[course_code]["courseId"] = data_obj["COURSECODE"][i]
                datas[course_code]["courseTitle"] = data_obj['COURSENAME'][i]
                datas[course_code]["courseType"] = data_obj['TEACHTYPE'][i]
                datas[course_code]["creditLect"] = data_obj['LECTURECREDIT'][i]
                datas[course_code]["creditNonLect"] = data_obj['NONLECTURECREDIT'][i]
                datas[course_code]["creditTotal"] = data_obj['TOTALCREDIT'][i]                            
               
                #if(str(course_code)[:4] == '2301'):
                    #print(course_code)

        elif(course_code not in datas):            
            datas[course_code] = {} 
            datas[course_code]["courseId"] = data_obj["COURSECODE"][i]
            datas[course_code]["courseTitle"] = data_obj['COURSENAME'][i]
            datas[course_code]["courseType"] = data_obj['TEACHTYPE'][i]
            datas[course_code]["creditLect"] = data_obj['LECTURECREDIT'][i]
            datas[course_code]["creditNonLect"] = data_obj['NONLECTURECREDIT'][i]
            datas[course_code]["creditTotal"] = data_obj['TOTALCREDIT'][i]
            
"""