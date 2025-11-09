from flask import Blueprint, render_template, request, send_file, make_response
from .models import Apartamento, Casa, Estudio
from .orcamento import OrcamentoService
import io

bp = Blueprint('main', __name__)

@bp.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@bp.route('/gerar', methods=['POST'])
def gerar():
    tipo = request.form.get('tipo')
    quartos = int(request.form.get('quartos') or 1)
    vaga = request.form.get('vaga') == 'on'
    possui_criancas = request.form.get('criancas') == 'on'
    parcelas = int(request.form.get('parcelas') or 1)

    if tipo == 'apartamento':
        imovel = Apartamento(quartos=quartos, vaga_garagem=vaga)
    elif tipo == 'casa':
        imovel = Casa(quartos=quartos, vaga_garagem=vaga)
    else:
        # estudio - ler campos especiais
        vagas_base = request.form.get('est_vagas_base') == 'on'
        vagas_extras = int(request.form.get('est_vagas_extras') or 0)
        imovel = Estudio(vagas_base=vagas_base, vagas_extras=vagas_extras)

    svc = OrcamentoService(imovel, possui_criancas=possui_criancas, parcelas_contrato=parcelas)
    resultado = svc.calcular()

    # preparar CSV
    csv_bytes = svc.gerar_csv_bytes()
    response = make_response(csv_bytes)
    response.headers.set('Content-Type', 'text/csv')
    response.headers.set('Content-Disposition', 'attachment', filename='orcamento_12_meses.csv')

    # Também podemos renderizar uma página com resumo; para simplicidade retornamos o CSV diretamente
    return response
