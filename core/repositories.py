from .models import LoteCultivo

class LoteRepository:

    @staticmethod
    def listar():
        return LoteCultivo.objects.all().order_by('-id')

    @staticmethod
    def crear(**data):
        return LoteCultivo.objects.create(**data)
