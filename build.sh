
#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate

python manage.py shell -c "from catalogo.models import Producto; from django.core.management import call_command; call_command('loaddata', 'productos.json') if not Producto.objects.exists() else print('Los productos ya están cargados')"
