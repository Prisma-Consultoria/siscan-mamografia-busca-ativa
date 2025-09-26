from typing import Optional
import pandas as pd
from werkzeug.datastructures import FileStorage


def is_pdf(file: Optional[FileStorage]) -> bool:
    """
    Valida se o arquivo é um PDF válido.
    
    Verifica tanto o tipo MIME quanto a extensão do arquivo para
    garantir que é realmente um PDF antes do processamento.
    
    Args:
        file: Arquivo enviado via upload
        
    Returns:
        bool: True se for um PDF válido, False caso contrário
        
    Preconditions:
        - file não deve ser None se filename não for vazia
        
    Business Rule:
        - Apenas arquivos PDF são aceitos para processamento de laudos SISCAN
    """
    if not file or not file.filename:
        return False
        
    return (
        file.mimetype == "application/pdf" 
        and file.filename.lower().endswith(".pdf")
    )


def is_valid_siscan_df(df: pd.DataFrame) -> bool:
    """
    Valida se o DataFrame contém dados de laudo SISCAN válidos.
    
    Verifica se os campos obrigatórios estão presentes e se
    contêm dados válidos para processamento.
    
    Args:
        df: DataFrame extraído do PDF
        
    Returns:
        bool: True se for um laudo SISCAN válido, False caso contrário
        
    Business Rules:
        - Todo laudo SISCAN deve conter pelo menos o nome do paciente
        - O DataFrame não pode estar vazio
        - Campos obrigatórios devem estar presentes
    """
    if df.empty:
        return False
        
    required_columns = ["paciente__nome"]
    
    # Verifica se colunas obrigatórias existem
    if not all(col in df.columns for col in required_columns):
        return False
        
    # Verifica se há pelo menos um nome de paciente válido
    return df["paciente__nome"].notna().any() and df["paciente__nome"].str.strip().astype(bool).any()