from dataclasses import dataclass

@dataclass
class Rotta:
    id: int
    id_magazzino1: int
    id_magazzino2: int
    distanza: float
    tipo_strada: str
    anno: int

    def __str__(self):
        return f"{self.id} {self.id_magazzino1} {self.id_magazzino2} {self.distanza} {self.tipo_strada} {self.anno}"

    def __hash__(self) -> int:
        return hash((self.id, self.id_magazzino1, self.id_magazzino2))
