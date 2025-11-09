import pandas as pd
from io import StringIO

VALOR_CONTRATO = 2000.0

class OrcamentoService:
    def __init__(self, imovel, possui_criancas=True, parcelas_contrato=1):
        self.imovel = imovel
        self.possui_criancas = possui_criancas
        if parcelas_contrato < 1 or parcelas_contrato > 5:
            raise ValueError('parcelas_contrato deve ser entre 1 e 5')
        self.parcelas_contrato = parcelas_contrato

    def calcular(self):
        base = self.imovel.valor_base()
        acresc = self.imovel.acrescimos()
        aluguel_bruto = base + acresc

        desconto = 0.0
        if self.imovel.tipo == 'apartamento' and not self.possui_criancas:
            desconto = 0.05 * aluguel_bruto

        aluguel_liquido = aluguel_bruto - desconto
        parcela_contrato = VALOR_CONTRATO / self.parcelas_contrato

        meses = []
        for m in range(1, 13):
            parcela_valor = parcela_contrato if m <= self.parcelas_contrato else 0.0
            total = round(aluguel_liquido + parcela_valor, 2)
            meses.append({
                'mes': m,
                'aluguel_liquido': round(aluguel_liquido,2),
                'parcela_contrato': round(parcela_valor,2),
                'total_a_pagar': total
            })

        df = pd.DataFrame(meses)
        return {
            'aluguel_bruto': round(aluguel_bruto,2),
            'desconto': round(desconto,2),
            'aluguel_liquido': round(aluguel_liquido,2),
            'parcelas_contrato': self.parcelas_contrato,
            'valor_parcela_contrato': round(parcela_contrato,2),
            'tabela': df
        }

    def gerar_csv_bytes(self):
        resultado = self.calcular()
        df = resultado['tabela']
        buf = StringIO()
        df.to_csv(buf, index=False, sep=';')
        return buf.getvalue().encode('utf-8')
