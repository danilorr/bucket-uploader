import time
import os
import pandas as pd
from datetime import datetime
from google.cloud import storage
import sys
sys.path.insert(1, f'C:/Users/{os.getlogin()}/repositorio_sn_dados/00_dados/0-movida-methods/')
from movida_methods import EmailSender


#################################################
################## UPLOAD TEST ##################
#################################################

def upload_to_bucket(destination_path="", destination_blob_name="", path_to_file="", bucket_name=""):
    """ Upload data to a bucket"""
    
    storage_client = storage.Client()
    bucket = storage_client.get_bucket(bucket_name)
    blob = bucket.blob(destination_path+destination_blob_name)
    blob.upload_from_filename(path_to_file)
    
    return blob.public_url

file_dict = {
            'De_Para Interno.csv' : f'P:\\Pricing\\15. Analise de Preços\\Base\\De_Para Interno.csv',
            }

for key in file_dict.keys():
    destination = f'arquivos_pricing/'
    file_name =   key
    local_file =  file_dict[key]
    bckt_name =   f'movida-prd-int-seminovos'

teste_return = upload_to_bucket(destination, file_name, local_file, bckt_name)
print(teste_return)
