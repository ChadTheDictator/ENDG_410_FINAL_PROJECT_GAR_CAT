# A collection of useful common functions
import pandas as pd
def get_data(apply_gar_fix:bool = False):
    "Helper function to directly get the feature matrix and target vector"
    raw_data = pd.read_csv('laptop_price - dataset.csv')
    target_vector = (raw_data['Price (Euro)'])
    feature_matrix = raw_data.drop(['Price (Euro)','Product'], axis='columns')
    
    if apply_gar_fix:
        #fixing memory column
        feature_matrix = _apply_memory_fix(feature_matrix)
        feature_matrix = _apply_company_fix(feature_matrix)

    return(feature_matrix,target_vector)



def _apply_memory_fix(feature_matrix):
    memory = feature_matrix['Memory']
    ssd = []
    hdd = []
    flash = []
    hybrid = []
    other = []

    for entry in memory:
        ssd_size = 0
        hdd_size = 0
        flash_size = 0
        hybrid_size = 0

        if 'HDD' in entry:
            print(entry)
            if 'SSD' in entry:
                ssd_size_str = entry.split(' +  ')
                if 'TB' in ssd_size_str[0]:
                    ssd_size= float((ssd_size_str[0].split('TB'))[0])*1024
                else:
                    ssd_size = float((ssd_size_str[0].split('GB'))[0])

                if 'TB' in ssd_size_str[1]:
                    hdd_size= float((ssd_size_str[1].split('TB'))[0])*1024
                else:
                    hdd_size = float((ssd_size_str[1].split('GB'))[0])
            elif 'Flash' in entry:
                flash_size_str = entry.split(' +  ')
                if 'TB' in flash_size_str[0]:
                    flash_size= float((flash_size_str[0].split('TB'))[0])*1024
                else:
                    flash_size = float((flash_size_str[0].split('GB'))[0])

                if 'TB' in flash_size_str[1]:
                    hdd_size= float((flash_size_str[1].split('TB'))[0])*1024
                else:
                    hdd_size = float((flash_size_str[1].split('GB'))[0])
            else:
                if 'TB' in entry:
                    hdd_size+= float((entry.split('TB'))[0])*1024
                else:
                    hdd_size+= float((entry.split('GB'))[0])
        elif 'SSD' in entry:
            raw = entry.split(' +  ')
            for i in raw:
                if 'TB' in i:
                    ssd_size+=float((i.split('TB'))[0])*1024
                elif 'Hybrid' in i:
                    if 'TB' in i:
                        hybrid_size+=float((i.split('TB'))[0])*1024
                    else:
                        hybrid_size+= float((i.split('GB'))[0])
                else:
                    ssd_size+= float((i.split('GB'))[0])
                
        elif 'Flash' in entry:
            if 'TB' in entry:
                flash_size+=float((entry.split('TB'))[0])*1024
            else:
                flash_size+= float((entry.split('GB'))[0])
        else:
            other.append(entry)

        ssd.append(ssd_size)
        hdd.append(hdd_size)
        flash.append(flash_size)
        hybrid.append(hybrid_size)

    mem_dict = {'ssd_size':ssd,'hdd_size':hdd,'flash_size':flash,'hybrid_size':hybrid}
    mem_df = pd.DataFrame(mem_dict)

    feature_matrix.drop(columns='Memory').join(mem_df)
    return feature_matrix

def _apply_company_fix(feature_matrix):
    company_column = feature_matrix['Company']
    company_dict_1 = {}
    new_vals = []
    for idx,item in enumerate(set(company_column)):
        company_dict_1[item]=idx
    for item in list(company_column):
        new_vals.append(company_dict_1[item])
    feature_matrix['Company']=new_vals
    return(feature_matrix)
