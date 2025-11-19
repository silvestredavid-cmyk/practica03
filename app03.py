from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///school.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

#definicion de modelos n - m escenario (B)

student_course = db.Table(
    "student_course",
    db.Column("student_id", db.Integer, db.ForeignKey("students.id"), primary_key=True),
    db.Column("course_id", db.Integer, db.ForeignKey("courses.id"), primary_key=True)
)

class Student(db.Model):
    __tablename__ = "students"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)

    courses = db.relationship("Course", secondary=student_course, back_populates="students")

    def __repr__(self):
        return f"<Estudiante: nombre={self.name}>"

    
class Course(db.Model):
    __tablename__ = "courses"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)

    students = db.relationship("Student", secondary=student_course, back_populates="courses")

    def __repr__(self):
        return f"<Curso: titulo={self.title}>"

    
def init_db():
        with app.app_context():
            db.create_all()
            print("Base de datos crreada satisfactoriamente")
            
def insert_data():
    with app.app_context(): 
        s1 = Student(name="Bruno Diaz")
        s2 = Student(name="Zacarias Flores")
        s3 = Student(name="Elsa Capunta")

        c1 = Course(title="Programación con Python")
        c2 = Course(title="JavaScript")
        c3 = Course(title="React")

        s1.courses.extend([c1, c2])
        s2.courses.append(c2)
        s3.courses.extend([c1, c3])

        db.session.add_all([s1, s2, s3, c1, c2, c3])
        db.session.commit()
        print("Estudiantes y cursos insertados correctamente") 
     
def query_data():
    with app.app_context():
        print("\nListado de estudiantes y cursos")
        students = Student.query.all()
        for s in students:
            print(f"\n{s.name} está inscrito en:")
            for c in s.courses:
                print(f" - {c.title}")

        print("\nListado de cursos y sus estudiantes")
        courses = Course.query.all()
        for c in courses:
            print(f"\n{c.title} tiene inscrito a:")
            for s in c.students:
                print(f" - {s.name}")


def update_relations():
    with app.app_context():
        print("\nAgregando un curso a un estudiante")
        stu = Student.query.filter_by(id=1).first()
        curso = Course.query.filter_by(id=2).first()
        if stu and curso:
            if curso not in stu.courses:  # <-- evita duplicados
                stu.courses.append(curso)
                db.session.commit()
                print("Inscripción actualizada")
            else:
                print("La relación ya existe, no se hace nada")


def delete_relation():
    with app.app_context():
        print("\nEliminación de la inscripción en un curso")
        stu = Student.query.filter_by(id=1).first()
        curso = Course.query.filter_by(id=3).first()
        if stu and curso:
            if curso in stu.courses:  # <-- verifica si existe antes de borrar
                stu.courses.remove(curso)
                db.session.commit()
                print("Se eliminó la inscripción")
            else:
                print("La relación no existía, nada que eliminar")
                
if __name__ == "__main__":
    #init_db()
    #insert_data()
    update_relations()
    #query_data()
        