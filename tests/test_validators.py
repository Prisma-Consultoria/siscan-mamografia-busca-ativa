import unittest
from unittest.mock import Mock
import pandas as pd
from src.utils.validators import is_pdf, is_valid_siscan_df


class TestValidators(unittest.TestCase):
    """Testes unitários para funções de validação."""
    
    def setUp(self):
        """Configura mocks para testes."""
        self.mock_pdf_file = Mock()
        self.mock_pdf_file.mimetype = "application/pdf"
        self.mock_pdf_file.filename = "test.pdf"
        
        self.mock_txt_file = Mock()
        self.mock_txt_file.mimetype = "text/plain"
        self.mock_txt_file.filename = "test.txt"
    
    def test_is_pdf_valid_file(self):
        """Testa validação de arquivo PDF válido."""
        self.assertTrue(is_pdf(self.mock_pdf_file))
    
    def test_is_pdf_invalid_mimetype(self):
        """Testa rejeição de arquivo com MIME type inválido."""
        self.assertFalse(is_pdf(self.mock_txt_file))
    
    def test_is_pdf_invalid_extension(self):
        """Testa rejeição de arquivo com extensão inválida."""
        self.mock_pdf_file.filename = "test.doc"
        self.assertFalse(is_pdf(self.mock_pdf_file))
    
    def test_is_pdf_none_file(self):
        """Testa comportamento com arquivo None."""
        self.assertFalse(is_pdf(None))
    
    def test_is_pdf_empty_filename(self):
        """Testa comportamento com filename vazio."""
        self.mock_pdf_file.filename = ""
        self.assertFalse(is_pdf(self.mock_pdf_file))
    
    def test_is_valid_siscan_df_valid(self):
        """Testa validação de DataFrame SISCAN válido."""
        df = pd.DataFrame({
            "paciente__nome": ["João Silva", "Maria Santos"],
            "paciente__data_do_nascimento": ["01/01/1980", "15/05/1975"]
        })
        self.assertTrue(is_valid_siscan_df(df))
    
    def test_is_valid_siscan_df_empty(self):
        """Testa rejeição de DataFrame vazio."""
        df = pd.DataFrame()
        self.assertFalse(is_valid_siscan_df(df))
    
    def test_is_valid_siscan_df_missing_column(self):
        """Testa rejeição de DataFrame sem coluna obrigatória."""
        df = pd.DataFrame({
            "outro_campo": ["valor1", "valor2"]
        })
        self.assertFalse(is_valid_siscan_df(df))
    
    def test_is_valid_siscan_df_empty_names(self):
        """Testa rejeição de DataFrame com nomes vazios."""
        df = pd.DataFrame({
            "paciente__nome": ["", None, "   "]
        })
        self.assertFalse(is_valid_siscan_df(df))
    
    def test_is_valid_siscan_df_mixed_names(self):
        """Testa aceitação de DataFrame com pelo menos um nome válido."""
        df = pd.DataFrame({
            "paciente__nome": ["", "João Silva", None]
        })
        self.assertTrue(is_valid_siscan_df(df))


if __name__ == "__main__":
    unittest.main()