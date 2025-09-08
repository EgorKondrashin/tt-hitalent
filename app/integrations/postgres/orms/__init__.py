import importlib
from pathlib import Path

# Получаем путь к текущей директории
current_dir = Path(__file__).parent

# Проходим по всем файлам в директории
for file in current_dir.iterdir():
    if file.suffix == '.py' and file.name != '__init__.py':
        module_name = file.stem
        importlib.import_module(f'.{module_name}', package=__name__)
