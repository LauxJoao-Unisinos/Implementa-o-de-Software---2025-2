
from __future__ import annotations
from . import db
class Tarefa(db.Model):
    __tablename__ = "tarefas"
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(255), unique=True, nullable=False, index=True)
    def __repr__(self) -> str:
        return f"<Tarefa id={self.id} descricao={self.descricao!r}>"
