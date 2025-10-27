import logging
import time
import os
import traceback
import pandas as pd
from datetime import datetime
from google.cloud import storage

import sys
sys.path.insert(1, f'C:/Users/{os.getlogin()}/repositorio_sn_dados/00_dados/0-movida-methods/')
from movida_methods import EmailSender


def send_error_email(error):
    email_from = os.getenv('EMAIL_DADOS')
    dest_list = pd.read_excel(f'P:\\Pricing\\14. Precificação\\Regras\\Lista de Destinatarios.xlsx',
                                sheet_name='Robô Erros')
    email_to = [i for i in dest_list.loc[~(dest_list['Destinatário'].isna())]['Destinatário']]
    file_name = 'Bucket Uploader'
    subject = f"ERROR {file_name} - {datetime.date(datetime.now()).strftime('%d.%m.%y')}"
    email_text = f'An error occured while executing: {file_name} process.\n ERROR: {error}'
    email_username = os.getenv('MOVIDA_EMAIL_2')
    email_password = os.getenv('MOVIDA_PWD_2')
    email_sender_obj = EmailSender(email_from, email_to, subject, email_text, email_username, email_password, files_to_attach=None, bcc_email=False, dev_email=True)
    email_sender_obj.start()
    print(f'ERROR - Email sent with success')


class MainBucketUploader:
    def __init__(self):
        pass
        
    def start(self):
        logger = logging.getLogger(__name__)
        file_handler = logging.FileHandler(
            f"C:/Users/{os.getlogin()}/repositorio_sn_dados/0_multiarea/bucket-uploader/logs/main_bucket_uploader_{datetime.now().strftime('%Y.%m.%d-%H.%M.%S')}.log",
            mode='w')
        logger.addHandler(file_handler)
        logger.setLevel(logging.DEBUG)
        log_format = '%(name)s:%(levelname)s %(asctime)s -  %(message)s'
        formatter = logging.Formatter(log_format)
        file_handler.setFormatter(formatter)
        year = datetime.today().year
        month = datetime.today().month
        if len(str(month)) == 1:
            month = '0' + str(month)
        
        logger.debug('Starting Class')
        try:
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
            
        except:
            tb = traceback.format_exc()
            logger.error(f'The following error occurred, terminating the program: {tb}')
            send_error_email(tb)
            print(tb)
            raise Exception(tb)
        logger.debug('MainBucketUploader Class finished with success')
        
if __name__ == '__main__':
    func = MainBucketUploader()
    func.start()
