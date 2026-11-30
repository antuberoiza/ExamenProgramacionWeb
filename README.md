# Proyecto Flask - Cálculo de compras e inicio de sesión
# Antonia Leiva Beroiza
# Bimestre 4, IPLACEX
Aplicación web con un menú principal y dos formularios:

- **Ejercicio 1 (Cálculo de compras):** recibe nombre, edad y cantidad de tarros de pintura ($9000 c/u). Descuento según edad: menores de 18, 0%; de 18 a 30, 15%; mayores de 30, 25%. Muestra el nombre, el total sin descuento, el descuento y el total a pagar.
- **Ejercicio 2 (Inicio de sesión):** usuarios registrados `juan` / `admin` y `pepe` / `user`. Muestra un mensaje de bienvenida o de error según las credenciales.

## Estructura

```
proyecto_flask_2/
├── app.py
├── requirements.txt
├── static/
│   └── style.css
└── templates/
    ├── index.html
    ├── ejercicio1.html
    └── ejercicio2.html
```

## Cómo ejecutarlo

```
pip install -r requirements.txt
python app.py
```

Luego abrir http://127.0.0.1:5000 en el navegador.

## Cómo subí a github: ejecutando cada una en la terminal
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/antuberoiza/ExamenProgramacionWeb.git
git push -u origin main