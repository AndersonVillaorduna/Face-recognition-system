

# Sistema de Reconocimiento Facial con FastAPI

Proyecto de reconocimiento facial utilizando Python, FastAPI, OpenCV y la librería `face_recognition`.

📦 Sistema de Reconocimiento Facial
│
├── 📂 app/
│   ├── 📜 main.py
│   │
│   ├── 📂 core/
│   │   ├── 📜 rc_core.py        # Orquestación del sistema
│   │   ├── 📜 capture.py        # Captura de rostros y guardado
│   │   ├── 📜 recognize.py      # Reconocimiento facial
│   │   └── 📜 utils.py          # Funciones auxiliares
│   │
│   ├── 📂 routers/
│   │   ├── 📜 users_router.py   # Endpoints de usuarios
│   │   └── 📜 faces_router.py   # Endpoints de rostros
│   │
│   ├── 📂 db/
│   │   ├── 📜 database.py       # Conexión a base de datos
│   │   └── 📜 models.py         # Modelos ORM
│   │
│   ├── 📂 schemas/
│   │   ├── 📜 user_schema.py
│   │   └── 📜 face_schema.py
│   │
│   └── 📂 logs/
│       └── 📜 app.log
│
├── 📂 data/
│   ├── 📂 faces/                # Almacenamiento de imágenes
│   └── 📂 encodings/            # Encodings si se guardan como archivos
│
├── 📂 tests/
│   ├── 📜 test_recognition.py
│   └── 📜 test_pipeline.py
│
├── 📜 requirements.txt          # Dependencias
├── 📜 README.md                 # Documentación del proyecto
├── 📜 .gitignore
└── 📜 run.py                    # Ejecutar la app






---

## 🚀 Instalación

### 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/tu_usuario/face-recognition-system.git
cd face-recognition-system



2️⃣ Crear entorno virtual
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows




3️⃣ Instalar dependencias
pip install -r requirements.txt


#⚠️ Nota importante sobre face-recognition y dlib

El paquete face-recognition ya depende de dlib, así que no se agrega manualmente aquí para evitar errores en Windows.
En caso aparesca un problema, intslar el dlib y el cmake separados.

pip install face-recognition


#Si falla en Windows, usar:#

pip install cmake
pip install dlib


▶️ Ejecutar App
python run.py


Luego abre:

http://127.0.0.1:8000/docs


🧠 Tecnologías usadas

| Componente             | Tecnología              |
| ---------------------- | ----------------------- |
| API                    | FastAPI                 |
| Reconocimiento facial  | face_recognition (dlib) |
| Procesamiento imágenes | OpenCV                  |
| Base de datos          | SQLite + SQLAlchemy     |
| Front visual           | Swagger UI              |


👤 Funcionalidades

✅ Registrar usuarios
✅ Captura de rostros
✅ Guardar imágenes y encodings
✅ Reconocimiento facial
✅ Logs del sistema


📌 Autor

Anderson Villaorduña Silva — Proyecto de reconocimiento facial
Universidad Cesar Vallejo / Curso: (Internet de las cosas)
