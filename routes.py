from flask import request, jsonify, Blueprint
from database import db
from models import Cliente
from auth import gerar_token, token_required
from flask_bcrypt import Bcrypt
import logging

logger = logging.getLogger(__name__)
routes = Blueprint("routes", __name__)
bcrypt = Bcrypt()

@routes.route("/register", methods=["POST"])

def register():
    data = request.json
    nome = data.get("nome")
    email = data.get("email")
    telefone = data.get("telefone")
    senha = data.get("senha")

    if not nome or not email or not senha:
        return jsonify ({"erro":"Os campos [Nome, email, senha] são obrigatorios."}), 400

    if Cliente.query.filter_by(email=email).first():
        return jsonify({"message":"Email já cadastrado."}), 400
    
    if Cliente.query.filter_by(telefone=telefone).first():
        return jsonify({"message":"Telefone já cadastrado."}), 400
    
    senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')
    novo_cliente = Cliente(nome=nome, email=email, telefone=telefone, senha_hash=senha_hash)
    
    try:

        db.session.add(novo_cliente)
        db.session.commit()
        logger.info(f"Cliente cadastrado: {email}")

    except Exception as erro:

        db.session.rollback()
        logger.info(f"Erro ao cadastrar cliente: {erro}")

        return jsonify({"erro":"Erro ao salvar cliente.", "Detalhes do erro: ": str(erro)}), 500
    
    token = gerar_token(novo_cliente.id)
    return jsonify({"message":"O cliente foi cadastrado com sucesso!", "token: ": token})

@routes.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    senha = data.get("senha")

    cliente = Cliente.query.filter_by(email=email).first()
    if cliente and bcrypt.check_password_hash(cliente.senha_hash, senha):
        logger.info(f"Login realizado por: {email}")
        token = gerar_token(cliente.id)
        return jsonify({"token: ": token})
    
    logger.warning(f"Tentativa de login invalida por: {email}")
    return jsonify({"message": "informações invalidas."}), 401

@routes.route("/clientes", methods=["GET"])
@token_required
def listar_clientes(current_user):
    
    logger.info(f"Listagem de clientes solicitada.")
    page = request.args.get("page", 1, type=int)

    clientes = Cliente.query.order_by(Cliente.nome).paginate(page=page, per_page=5)

    output = []

    for c in clientes:
        output.append({
            "id": c.id,                   
            "nome": c.nome,
            "email": c.email,
            "telefone": c.telefone
})
        
    return jsonify({
        "clientes": output,
        "pagina": page,
        "total": clientes.total
    })
    
@routes.route("/clientes/<int:id>", methods=["PUT"])
@token_required
def atualizar_cliente(current_user, id):
    data = request.json
    cliente = Cliente.query.get_or_404(id)
    cliente.nome = data.get("nome", cliente.nome)
    cliente.email = data.get("email", cliente.email)
    cliente.telefone = data.get("telefone", cliente.telefone)
    db.session.commit()
    logger.info(f"Atualização no cliente: {cliente.email}")
    return jsonify({"message":"Cliente atualizado com sucesso!"})

@routes.route("/clientes/<int:id>", methods=["DELETE"])
@token_required
def deletar_cliente(current_user, id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()

    logger.info(f"Cliente {id} deletado.")
    return jsonify({"message":"Cliente excluido com sucesso!"})
