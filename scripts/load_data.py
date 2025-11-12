"""
Script de carga de dados - customers.csv → MySQL
"""
import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

# Carrega variáveis do .env
load_dotenv()

def load_csv_data(filepath):
    """Lê arquivo CSV e retorna DataFrame"""
    print(f"Lendo arquivo: {filepath}")
    df = pd.read_csv(filepath)
    print(f"{len(df)} linhas carregadas")
    
    return df

def main():
    print("Script iniciado!\n")
    
    # Testa leitura do CSV
    CSV_PATH = "raw-data/customers.csv"
    df = load_csv_data(CSV_PATH)
    
    # Mostra primeiras linhas
    print("\n Primeiras 3 linhas:")
    print(df.head(3))
    
if __name__ == "__main__":
    main()