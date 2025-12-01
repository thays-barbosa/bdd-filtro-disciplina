# 📚 BDD - Filtro de Disciplinas (Behave Python)

Este projeto demonstra a aplicação da metodologia Behavior-Driven Development (BDD) usando a linguagem Gherkin e a ferramenta Behave em Python.

O objetivo é testar e validar o comportamento de uma funcionalidade de Filtro de Disciplinas em um sistema acadêmico simulado.

🚀 Como Executar o Projeto

Siga os passos abaixo para configurar e executar os testes de BDD em seu ambiente local.

1. Pré-requisitos

Você precisa ter o Python 3.x instalado.

2. Configuração do Ambiente Virtual

É altamente recomendável usar um ambiente virtual (venv) para isolar as dependências do projeto.

# Cria o ambiente virtual
python -m venv venv

# Ativa o ambiente virtual (Windows PowerShell)
. venv/Scripts/Activate.ps1
# Ou (Mac/Linux/Git Bash)
source venv/bin/activate


3. Instalação de Dependências

Com o ambiente ativado, instale o behave usando o arquivo requirements.txt:

pip install -r requirements.txt


4. Execução dos Testes

O Behave lerá automaticamente os arquivos .feature na pasta features/ e buscará as implementações de cada passo na pasta features/steps/.

Execute o comando a seguir na raiz do projeto:

behave


Resultado Esperado

Se a execução for bem-sucedida, você verá o seguinte resultado, indicando que todos os 3 cenários passaram:

3 scenarios passed, 0 failed, 0 skipped
18 steps passed, 0 failed, 0 skipped
Took 0min X.XXXs

# 📝 Cenários de Teste

O arquivo filtro_disciplinas.feature contém três cenários principais para garantir que a funcionalidade de filtro opere corretamente sob diferentes condições:

Filtro por nome: Verifica se a busca parcial por nome encontra a disciplina correta e exclui as irrelevantes.

Filtro por período letivo: Verifica se o filtro por uma propriedade específica (período) retorna a disciplina correta.

Filtro sem resultados: Verifica se, ao buscar um termo inexistente, o sistema retorna uma mensagem de erro apropriada e a lista de resultados está vazia.
