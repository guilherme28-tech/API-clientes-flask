from database import db

class Cliente(db.Model):
    __tablename__ = 'clientes'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    telefone = db.Column(db.String(20), unique=True)
    senha_hash = db.Column(db.String(128))

    
    def __repr__(self):
        return f"Cliente {self.nome}"