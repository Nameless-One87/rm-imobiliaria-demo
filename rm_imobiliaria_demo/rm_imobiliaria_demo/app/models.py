from dataclasses import dataclass


@dataclass
class Imovel:
    tipo: str
    quartos: int = 1
    vaga_garagem: bool = False

    def valor_base(self) -> float:
        raise NotImplementedError

    def acrescimos(self) -> float:
        return 0.0


class Apartamento(Imovel):
    def __init__(self, quartos=1, vaga_garagem=False):
        super().__init__('apartamento', quartos, vaga_garagem)

    def valor_base(self) -> float:
        return 700.0

    def acrescimos(self) -> float:
        acresc = 0.0
        if self.quartos == 2:
            acresc += 200.0
        if self.vaga_garagem:
            acresc += 300.0
        return acresc


class Casa(Imovel):
    def __init__(self, quartos=1, vaga_garagem=False):
        super().__init__('casa', quartos, vaga_garagem)

    def valor_base(self) -> float:
        return 900.0

    def acrescimos(self) -> float:
        acresc = 0.0
        if self.quartos == 2:
            acresc += 250.0
        if self.vaga_garagem:
            acresc += 300.0
        return acresc


class Estudio(Imovel):
    def __init__(self, vagas_base=False, vagas_extras=0):
        # Estudio não usa 'quartos' nem 'vaga_garagem' do dataclass
        super().__init__('estudio', quartos=0, vaga_garagem=False)
        self.vagas_base = vagas_base
        self.vagas_extras = vagas_extras

    def valor_base(self) -> float:
        return 1200.0

    def acrescimos(self) -> float:
        acresc = 0.0
        if self.vagas_base:
            acresc += 250.0
        if self.vagas_extras and self.vagas_extras > 0:
            acresc += 60.0 * self.vagas_extras
        return acresc
