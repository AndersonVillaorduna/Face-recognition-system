

# Sistema de Reconocimiento Facial con FastAPI

Proyecto de reconocimiento facial utilizando Python, FastAPI, OpenCV y la librería `face_recognition`.

## 📂 Estructura del Proyecto

📦 Sistema de Reconocimiento Facial

├── 📂 data/
│   ├── 📂 encodings/
│   └── 📂 faces/
├── 📂 db/
│   ├── 📜 database.py
│   ├── 📜 init.py
│   └── 📜 models.py
├── 📂 Src/
│   ├── 📂 core/
│   │   ├── 📜 capture.py
│   │   ├── 📜 encode.py
│   │   ├── 📜 rc_core.py
│   │   └── 📜 recognize.py
│   └── 📂 routers/
│       ├── 📜 face_schemas.py
│       ├── 📜 faces_routes.py
│       └── 📜 routes.py
├── 📂 tests/
│   ├── 📜 test_recognition.py
│   └── 📜 test.pipeline.py
├── 📜 .gitignore
├── 📜 README.md
└── 📜 requeriments.txt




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
