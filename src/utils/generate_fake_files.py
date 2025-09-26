import logging
from pathlib import Path

from faker import Faker
from faker_file.providers.pdf_file import PdfFileProvider
from faker_file.providers.pdf_file.generators.reportlab_generator import ReportlabPdfGenerator
from faker_file.providers.txt_file import TxtFileProvider
from faker_file.storages.filesystem import FileSystemStorage

logger = logging.getLogger(__name__)

def generate_test_files() -> None:
    """
    Gera arquivos de teste falsos para validação de upload.
    
    Cria um arquivo TXT e um PDF inválido para testar a validação
    de tipos de arquivo na aplicação.
    """
    # Caminho onde os arquivos serão salvos
    output_dir = Path(__file__).resolve().parents[2] / "tests" / "files"
    
    # Cria o diretório se não existir
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Configura o armazenamento local
    storage = FileSystemStorage(
        root_path=output_dir.parent,  # /tests
        rel_path="files"
    )
    
    # Instância do Faker
    faker = Faker()
    faker.add_provider(TxtFileProvider)
    faker.add_provider(PdfFileProvider)
    
    # Gera arquivo TXT com nome fixo: example.txt
    txt_file = faker.txt_file(basename="example", extension="txt", storage=storage)
    logger.info("TXT gerado: %s", txt_file.data['filename'])
    
    # Gera arquivo PDF com nome fixo: invalid_pdf.pdf
    pdf_file = faker.pdf_file(
        basename="invalid_pdf",
        extension="pdf",
        storage=storage,
        pdf_generator_cls=ReportlabPdfGenerator
    )
    logger.info("PDF gerado: %s", pdf_file.data['filename'])

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    generate_test_files()
