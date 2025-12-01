import os
import io

FEATURE_CONTENT = """Funcionalidade: Filtro de Disciplinas
Como um usuário,
Quero poder filtrar a lista de disciplinas disponíveis
Para encontrar rapidamente as disciplinas que me interessam.

Cenário: Filtro por nome de disciplina encontra resultados
Dado que estou na página de busca de disciplinas
E existem as disciplinas "Cálculo I (MAT101)", "Física I (FIS101)" e "Química I (QUI101)" disponíveis
Quando eu preencho o campo de busca com "Cálculo"
E clico no botão "Filtrar"
Então devo ver a disciplina "Cálculo I (MAT101)" na lista de resultados
E não devo ver as disciplinas "Física I (FIS101)" e "Química I (QUI101)"

Cenário: Filtro por período letivo
Dado que estou na página de busca de disciplinas
E existem as disciplinas "Redes de Computadores" (oferecida em "2024.1") e "Sistemas Operacionais" (oferecida em "2024.2")
Quando eu seleciono o período "2024.1"
E clico no botão "Filtrar"
Então devo ver a disciplina "Redes de Computadores"
E não devo ver a disciplina "Sistemas Operacionais"

Cenário: Filtro sem resultados
Dado que estou na página de busca de disciplinas
E existem disciplinas disponíveis (como "Cálculo I" e "Álgebra Linear")
Quando eu preencho o campo de busca com "Astronomia"
E clico no botão "Filtrar"
Então devo ver a mensagem "Nenhuma disciplina encontrada para o termo 'Astronomia'."
E a lista de disciplinas deve estar vazia"""

os.makedirs("features", exist_ok=True)

with io.open(os.path.join("features", "filtro_disciplinas.feature"), "w", encoding="utf-8") as f:
    f.write(FEATURE_CONTENT)

print("✅ Arquivo features/filtro_disciplinas.feature foi recriado com codificação limpa.")