# A collection of useful common functions
import pandas as pd
def get_data():
    "Helper function to directly get the feature matrix and target vector"
    raw_data = pd.read_csv('laptop_price - dataset.csv')
    target_vector = (raw_data['Price (Euro)'])
    feature_matrix = raw_data.drop('Price (Euro)', axis='columns')
    return(feature_matrix,target_vector)