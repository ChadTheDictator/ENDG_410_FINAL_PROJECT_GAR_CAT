# A collection of useful common functions
import pandas as pd
import re
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

def get_data(apply_gar_fix:bool = False, scale:bool = False):
    "Helper function to directly get the feature matrix and target vector"
    raw_data = pd.read_csv('laptop_price - dataset.csv')
    target_vector = (raw_data['Price (Euro)'])
    feature_matrix = raw_data.drop(['Price (Euro)','Product'], axis='columns')
    ct = None

    # Optional data pre-processing
    if apply_gar_fix:
        #fixing memory column
        feature_matrix = _apply_memory_fix(feature_matrix)

        #fixing company column
        feature_matrix = _apply_company_fix(feature_matrix)

        #fixing resolution column
        feature_matrix = _apply_res_fix(feature_matrix)
        ct = ColumnTransformer(
            ("onehot", OneHotEncoder(sparse_output=False), ['Product','TypeName','CPU_Company','CPU_Type','Memory','GPU_Company','GPU_Type','OpSys'])
            )
    
    if scale:
        ct = ColumnTransformer(
            ("onehot", OneHotEncoder(sparse_output=False), ['Company','Product','TypeName','ScreenResolution','CPU_Company','CPU_Type','Memory','GPU_Company','GPU_Type','OpSys'])
            )

    return(feature_matrix,target_vector,ct)

def _apply_memory_fix(feature_matrix):
    '''
    Part of "Garfix" system, aims to improve model performance and processing time by removing need for encoding
    that would only serve to add unnecessary columns that the models would
    not be able to get much from (binary columns with only a few positive values).
    by turning categorical text data into numerical values the model can better work with.

    Replaces Feature Memory(str, 39 unique values) with 
    - ssd_size: float
    - hdd_size: float
    - flash_size: float
    - hybrid_size: float
    ------
    Args:
        feature_matrix: Dataframe
    
    Returns:
        new_feature_matrix: Dataframe
    '''
    memory = feature_matrix['Memory']
    ssd = [] # list of SSD sizes in GB
    hdd = [] # list of HDD sizes in GB
    flash = [] # list of flashdrive sized in GB
    hybrid = [] # list of hybrid sizes in GB
    other = []

    for entry in memory:
        ssd_size = 0
        hdd_size = 0
        flash_size = 0
        hybrid_size = 0

        if 'HDD' in entry:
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

    new_matrix = feature_matrix.drop(columns='Memory').join(mem_df)
    return new_matrix

def _apply_company_fix(feature_matrix):
    '''
    Part of "Garfix" system, aims to improve model performance by reducing the number of
    columns that might have to be made from categorical string data due to encoding. This
    does this by turning the string data into categorical numerical data that is easier for the computer to
    work with.

    Args:
        feature_matrix: Dataframe
    Returns:
        new_feature_matrix: Dataframe
    '''
    company_column = feature_matrix['Company']
    company_dict_1 = {}
    new_vals = []
    for idx,item in enumerate(set(company_column)):
        company_dict_1[item]=idx
    for item in list(company_column):
        new_vals.append(company_dict_1[item])
    feature_matrix['Company']=new_vals
    return(feature_matrix)

def _apply_res_fix(feature_matrix):
    '''
    Part of "Garfix" system, aims to improve model performance by reducing the number of
    columns that might have to be made from categorical string data due to encoding.

    Replaces column 'ScreenResolution'(str, 40 unique values) with:
    - size_w: float
    - size_h: float
    - hd_class: float,  {0: no HD, 1: Full HD, 2: 4k Ultra HD, 3: Quad HD+}
    - has_ips: int, binary
    - is_touchscreen: int, binary
    - is_retina: int, binary

    ------
    Args:
        feature_matrix: Dataframe
    Returns:
        new_feature_matrix: Dataframe
    '''
    resolution = feature_matrix['ScreenResolution']
    size_w = []
    size_h = []
    hd_classification=[]
    ips = []
    touchscreen = []
    retina = []

 
    try:
        for entry in resolution:
            hd_class = 0 # base of no HD
            has_ips = 0 # binary, default of False
            is_touchscreen = 0 # binary, default value of False
            has_retina = 0 # binary, default value of False
            lst = entry.split(' ')

            if 'IPS' in lst: has_ips = 1
            if 'Touchscreen' in lst: is_touchscreen = 1
            if 'Retina' in lst: has_retina = 1
            if any(re.search(r'HD.*',i) for i in lst):
                try:
                    modifier = lst[(lst.index("HD")-1)]
                except Exception as e:
                    modifier = lst[(lst.index('HD+')-1)]
                if modifier == 'Full':
                    hd_class = 1 # Full HD considered "Standard" HD resolution
                elif modifier == 'Ultra':
                    hd_class = 2 # 4k Ultra HD
                elif modifier == 'Quad':
                    hd_class = 3 # Quad HD+

            w,h = lst[-1].split('x') # Always last item in the list
            # would rather have 2 numerical columns instead of multiple encoded ones
            size_w.append(int(w))
            size_h.append(int(h))
            ips.append(has_ips)
            touchscreen.append(is_touchscreen)
            hd_classification.append(hd_class)
            retina.append(has_retina)

        resolution_dict = {
            'size_w':size_w,
            'size_h':size_h,
            'hd_class':hd_classification,
            'has_ips':ips,
            'is_touchscreen':is_touchscreen,
            'is_retina':retina
        }
    except Exception as e:
        print('Error Performing Resolution Garfix, Reverting Feature matrix')
        return(feature_matrix)
    else:
        res_df = pd.DataFrame(resolution_dict)
        new_matrix = feature_matrix.drop('ScreenResolution',axis='columns').join(res_df)
        return(new_matrix)

