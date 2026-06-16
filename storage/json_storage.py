# TODO adicionar o carregamento de entradas via json

import json 
from pathlib import Path
from models.entry import Entry

DATA_PATH = Path("data/entries.json")

def load_entries() -> list[Entry]:
    if not DATA_PATH.exists():
        return [] # * Retorna uma lista vazia se o arquivo não existir
    
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)
        
    return [Entry.from_dict(entry) for entry in data] # * Retorna uma lista de instancias de Entry a partir dos dicionários carregados do arquivo JSON

def save_entries(entries: list[Entry]) -> None:
    DATA_PATH.parent.mkdir(exist_ok=True) # * Cria o diretório se não existir
    
    data = [entry.to_dict() for entry in entries] # * Converte cada instancia de Entry em um dicionário
    
    with open(DATA_PATH, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)