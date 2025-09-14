import yaml
import os

def get_yaml_data(yaml_path):
    with open(yaml_path, 'r', encoding="UTF-8") as file:
        file_data = file.read()
    data = yaml.load(file_data,Loader=yaml.FullLoader)
    return data