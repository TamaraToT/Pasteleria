
# Pastelería Dulce Tentación

## Descripción del proyecto

Este proyecto consiste en el desarrollo de una aplicación web para una pastelería, donde los usuarios pueden registrarse, iniciar sesión, revisar el catálogo de productos y realizar encargos.

El sistema permite administrar productos, consultar líneas de productos y gestionar encargos asociados a cada usuario.

Además, cuenta con una API REST que permite consultar productos y líneas, crear encargos y modificar productos mediante autenticación JWT y permisos de usuario.

## Tecnologías utilizadas

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite
- HTML y CSS
- Git y GitHub


## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/TamaraToT/Pasteleria.git
cd Pasteleria
```

### 2. Crear un entorno virtual

```bash
python -m venv venv
```

### 3. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Aplicar migraciones

```bash
python manage.py migrate
```

### 6. Iniciar el servidor


python manage.py runserver

Luego ingresar desde el navegador a:

http://127.0.0.1:8000/


### Usuarios de prueba

| Usuario | Contraseña | Tipo de cuenta |
|---|---|---|
| admin | Inacap.2026 | Superusuario |
| cocina | Inacap.2026 | Personal de cocina (staff) |
| cliente1 | Inacap.2026 | Cliente |
| cliente2 | Inacap.2026 | Cliente |

Las cuentas permiten probar las distintas funcionalidades y permisos del sistema.


## API REST

La API permite consultar líneas y productos, gestionar encargos y actualizar productos según los permisos del usuario.

### Rutas públicas

No requieren autenticación.

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/lineas/` | Listar líneas de productos |
| GET | `/api/productos/` | Listar productos |
| GET | `/api/productos/<id>/` | Consultar detalle de un producto |

### Filtros y búsqueda

La ruta `/api/productos/` permite filtrar y buscar productos:

- `?linea=1`: filtra por línea.
- `?buscar=torta`: busca por nombre o descripción.
- `?linea=1&buscar=hoja`: combina ambos filtros.

### Autenticación JWT

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/api/token/` | Obtener token de acceso y actualización |
| POST | `/api/token/refresh/` | Renovar token de acceso |

### Rutas privadas

Requieren un token JWT válido.

| Método | Ruta | Descripción | Permisos |
|---|---|---|---|
| GET | `/api/encargos/` | Listar encargos propios | Usuario autenticado |
| POST | `/api/encargos/` | Crear un encargo | Usuario autenticado |
| GET | `/api/encargos/<id>/` | Consultar un encargo propio | Usuario autenticado |
| PATCH | `/api/productos/<id>/` | Modificar precio, stock o disponibilidad | Personal staff |

La API no permite eliminar productos mediante DELETE.


### Ejemplo de uso con PowerShell

Obtener los tokens JWT:

```powershell
$datos = @{
    username = "cliente1"
    password = "Inacap.2026"
} | ConvertTo-Json

$respuesta = Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/token/" -Method POST -Body $datos -ContentType "application/json"
```

Utilizar el token de acceso:

```powershell
$headers = @{
    Authorization = "Bearer $($respuesta.access)"
}

Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/encargos/" -Headers $headers
```


## Estado del despliegue

Actualmente, el proyecto se ejecuta de manera local mediante el servidor de desarrollo de Django.

Dirección local:

http://127.0.0.1:8000/

El despliegue en un entorno de producción con HTTPS se encuentra pendiente.
