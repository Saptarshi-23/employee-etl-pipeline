import glob
import pandas as pd
from datetime import datetime

def extract_from_csv(file_to_process):
    '''Used for extracting data from a CSV file.'''
    dataframe = pd.read_csv(file_to_process)
    return dataframe

def extract_from_json(file_to_process):
    '''Used for extracting data from a JSON file.'''
    dataframe = pd.read_json(file_to_process)
    return dataframe

def extract():
    '''Used for extracting large chunks of data from different sources.'''
    
    extracted_data = pd.DataFrame(columns=['name','height','weight'])   #creating empty dataframe with column names.
    
    for csvfile in glob.glob('data/raw/*.csv'):    #Used for iterating through every csv file present in dataset.
        extracted_data = pd.concat([extracted_data,extract_from_csv(csvfile)], ignore_index = True)

    for jsonfile in glob.glob('data/raw/*.json'):   #Similarly used for iterating through every json file in dataset.
        extracted_data = pd.concat([extracted_data,extract_from_json(jsonfile)], ignore_index = True)

    return extracted_data       #Returns a DataFrame with all data present inside it.

def transform(data):
    #Convert the inches to meter and round off to two decimal places.
    data['height'] = round(data.height*0.0254, 2)

    #Convert pounds to kilograms and round off to two decimal places.
    data['weight'] = round(data.weight*0.45359237, 2)
    return data

def load(targetfile,data_to_load):
    data_to_load.to_csv(targetfile)

def log(message):
    timestamp_format = '%Y-%h-%d-%H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    with open("logs/logfile.txt","a") as f:
        f.write (timestamp + '' + message + '\n')

def main():
    log("ETL job started...")

    log("Extract phase started")
    extracted_data = extract()
    log("Extraction completed.")

    log("Transform phase started.")
    transformed_data = transform(extracted_data)
    log("Transformation completed.")

    log("Load phase started.")
    targetfile = 'data/processed/final.csv'
    load(targetfile,transformed_data)
    log("Loading successfully")

    log("ETL Job has ended.")

if __name__=='__main__':
    main()