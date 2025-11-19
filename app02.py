from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    posts = db.relationship('Post', back_populates='user', cascade='all, delete-orphan')
    def __repr__(self):
        return f"<Usuario: {self.name}, Correo: {self.email}>"

class Post(db.Model):
    __tablename__ = 'posts'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    user = db.relationship('User', back_populates='posts')
    def __repr__(self):
        return f"<Post(title={self.title}, user={self.user.name})>"

def init_db():
    with app.app_context():
        db.drop_all()
        db.create_all()
        print("Base de datos creada satisfactoriamente")

def insert_data():
    with app.app_context():
        user1 = User(name="Bruno Diaz", email="bruno@mail.com")
        user2 = User(name="Ricardo Tapia", email="ricky@mail.com")
        user3 = User(name="Zacarias Flores", email="zaca@mail.com")

        post1 = Post(title="Primer Post de Bruno", content="Primera publicación de Bruno", user=user1)
        post2 = Post(title="Segundo Post de Bruno", content="Segunda publicación de Bruno", user=user1)
        post3 = Post(title="Primer Post de Ricardo", content="Primera publicación de Ricardo", user=user2)
        post4 = Post(title="Primer Post de Zacarias", content="Primera publicación de Zacarias", user=user3)

        db.session.add_all([user1, user2, user3, post1, post2, post3, post4])
        db.session.commit()
        print("Usuarios y publicaciones insertados correctamente")

def query_data():
    with app.app_context():
        users = User.query.all()
        for user in users:
            print(f"\nUsuario: {user.name} ({user.email})")
            for post in user.posts:
                print(f"  → {post.title}: {post.content}")

def update_data():
    with app.app_context():
        post = Post.query.filter_by(id=3).first()
        if post:
            post.content = "Entrada actualizada de Ricardo"
            db.session.commit()
            print("Entrada actualizada exitosamente")

def delete_data():
    with app.app_context():
        user = User.query.filter_by(id=1).first()
        if user:
            db.session.delete(user)
            db.session.commit()
            print(f"Usuario '{user.name}' eliminado correctamente")

if __name__ == '__main__':
    #init_db()
    #insert_data()
    query_data()
    #update_data()
    delete_data()
