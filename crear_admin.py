from app import create_app, db
from app.models import Usuario
from werkzeug.security import generate_password_hash

app = create_app()
app.app_context().push()

admin = Usuario(
    email="admin@admin.com",
    password=generate_password_hash("admin123"),
    rol="admin"
)

db.session.add(admin)
db.session.commit()

print("ADMIN CREADO")
