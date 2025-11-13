import pandas as pd

def parse_vac_data(vac):
    # Берем нужные поля из вакансий
    data = []
    for v in vac: