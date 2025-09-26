import logging
from flask import Flask, render_template, request, redirect, url_for, session, flash
from dotenv import load_dotenv

from src.utils.validators import is_pdf
from src.services.config import Config
from src.services.mammography import ReportService

load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)

logger = logging.getLogger(__name__)


@app.route("/", methods=["GET", "POST"])
def login():
    """
    Rota de autenticação por token.
    
    Valida o token fornecido pelo usuário contra o token configurado
    e redireciona para a página de upload se válido.
    """
    if request.method == "POST":
        token = request.form.get("token")
        if token == app.config["TOKEN"]:
            session["logged_in"] = True
            return redirect(url_for("upload"))
        else:
            flash("Token incorreto!")
    return render_template("login.html.j2")


@app.route("/upload", methods=["GET", "POST"])
def upload():
    """
    Rota principal para upload e processamento de PDFs de mamografia.
    
    Valida autenticação, tipo de arquivo e processa o PDF usando
    o extrator de laudos para gerar planilha Excel.
    """
    if not session.get("logged_in"):
        return redirect(url_for("login"))

    download_url = None
    error_message = None

    if request.method == "POST":
        file = request.files.get("file")
        if file and file.filename != "":
            if not is_pdf(file):
                error_message = "Formato de arquivo inválido! Por favor envie um arquivo PDF."
                logger.warning("Arquivo inválido recebido: %s", file.filename)
                return render_template("upload.html.j2", download_url=download_url or "", error_message=error_message)
            
            try:
                report_service = ReportService(file)
                download_url = report_service.build_excel()
            except ValueError as e:
                error_message = str(e)
                logger.error("Erro ao processar PDF: %s", error_message)
                return render_template("upload.html.j2", download_url=download_url or "", error_message=error_message)
            
    return render_template("upload.html.j2", download_url=download_url or "")