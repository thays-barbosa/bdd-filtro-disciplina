import io
import os

INI_CONTENT = """[behave]
lang = pt"""

with io.open(os.path.join(".", "behave.ini"), "w", encoding="utf-8") as f:
    f.write(INI_CONTENT)

print("✅ Arquivo behave.ini foi recriado com sucesso e codificação limpa.")