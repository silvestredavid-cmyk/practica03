from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tutorial.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Definición del modelo 
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return f"<user(name={self.name}, email={self.email})>"

# Función para inicializar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print("Base de datos creada satisfactoriamente")

# Operaciones CRUD
def insert_users():
    with app.app_context():
        # Verificar si ya existen usuarios antes de insertar (evita duplicados)
        if User.query.first() is None:
            user1 = User(name="Bruno Diaz", email="bruno@mail.com")
            user2 = User(name="Ricardo Tapia", email="ricky@mail.com")
            user3 = User(name="Zacarias Flores", email="zaca@mail.com")
            user4 = User(name="Pepe Perez", email="pepe@mail.com")

            db.session.add_all([user1, user2, user3, user4])
            db.session.commit()
            print("Usuarios insertados")
        else:
            print("Los usuarios ya existen, no se insertaron nuevamente")

# Consultas de base de datos
def query_users():
    with app.app_context():
        print("\nListado de usuarios")
        users = User.query.all()
        for item in users:
            print(item)

        # Consultas que cumplen ciertas condiciones
        print("\nListado de registros filtrados (ID >= 2)")
        filtrados = User.query.filter(User.id >= 2).all()
        for item in filtrados:
            print(item)
        
        # Consulta de un solo registro
        print("\nObtener un solo registro (ID = 1)")
        user = User.query.filter_by(id=1).first()
        if user:
            print(user)
        else:
            print("Usuario no encontrado")

# Actualizar un registro
def update_user():
    with app.app_context():
        print("\nActualización de un registro")
        user = User.query.filter_by(id=1).first()
        if user:
            # Cambiamos solo el nombre, y el email lo dejamos igual para no duplicar
            user.name = "Pepe Trueno"
            # user.email = "pepe.trueno@mail.com"  # <-- puedes usar otro email si quieres cambiarlo
            db.session.commit()
            print("Usuario actualizado:", user)
        else:
            print("Usuario no encontrado")

# Eliminar un registro
def delete_user():
    with app.app_context():
        print("\nEliminación de registro")
        user = User.query.filter_by(id=3).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            print("Usuario eliminado satisfactoriamente")
        else:
            print("Usuario no encontrado")

if __name__ == '__main__':
    init_db()
    insert_users()
    query_users()
    update_user()
    delete_user()
