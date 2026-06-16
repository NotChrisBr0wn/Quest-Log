from dataclasses import dataclass, asdict

# * Classe que representa dados de uma entrada no backlog
@dataclass
class Entry:
    title: str
    category: str
    status: str
    progress: str
    rating: int | None = None
    
    # * Converte a instancia de entry em um dicionário
    def to_dict(self) -> dict:
        return asdict(self)
    
    # * Método de classe para criar uma instancia de entry a partir de um dicionário
    @classmethod
    def from_dict(cls, data: dict) -> "Entry":
        return cls(
            title=data["title"],
            category=data["category"],
            status=data["status"],
            progress=data["progress"],
            rating=data.get("rating")   
        )