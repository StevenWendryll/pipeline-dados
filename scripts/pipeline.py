from ingestao import gerar_dados
from transformacao import transformar_dados

def run_pipeline():
    print("Iniciando pipeline...")
    
    gerar_dados()
    transformar_dados()
    
    print("Pipeline finalizada com sucesso!")

if __name__ == "__main__":
    run_pipeline()