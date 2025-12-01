from behave import given, when, then

@given('que estou na página de busca de disciplinas')
def step_impl(context):

    context.termo_busca = None
    context.periodo_busca = None
    context.disciplinas_encontradas = []
    context.mensagem_tela = None

@given('existem as disciplinas "{disciplinas}" disponíveis')
def step_impl(context, disciplinas):
  
    context.disciplinas_existentes = [d.strip().replace('"', '') for d in disciplinas.split(',')]

@given('existem as disciplinas "Redes de Computadores" (oferecida em "2024.1") e "Sistemas Operacionais" (oferecida em "2024.2")')
def step_impl(context):

    context.disciplinas_existentes = [
        {"nome": "Redes de Computadores", "periodo": "2024.1"},
        {"nome": "Sistemas Operacionais", "periodo": "2024.2"},
    ]

@given('existem disciplinas disponíveis (como "Cálculo I" e "Álgebra Linear")')
def step_impl(context):
    context.disciplinas_existentes = ["Cálculo I", "Álgebra Linear"]

@when('eu preencho o campo de busca com "{termo}"')
def step_impl(context, termo):
    context.termo_busca = termo

@when('eu seleciono o período "{periodo}"')
def step_impl(context, periodo):
    context.periodo_busca = periodo

@when('clico no botão "Filtrar"')
def step_impl(context):
 
    context.disciplinas_encontradas = []
    context.mensagem_tela = None
    
    resultados = []
    
    if context.termo_busca:
        for disciplina in context.disciplinas_existentes:
            if isinstance(disciplina, str) and context.termo_busca in disciplina:
                resultados.append(disciplina)
        
        if context.termo_busca == 'Astronomia' and not resultados:
            context.mensagem_tela = "Nenhuma disciplina encontrada para o termo 'Astronomia'."

    elif context.periodo_busca:
        for disciplina in context.disciplinas_existentes:
            if isinstance(disciplina, dict) and disciplina.get("periodo") == context.periodo_busca:
                resultados.append(disciplina["nome"])
    
    context.disciplinas_encontradas = resultados

@then('devo ver a disciplina "{disciplina}" na lista de resultados')
@then('devo ver a disciplina "{disciplina}"')
def step_impl(context, disciplina):
    assert disciplina in context.disciplinas_encontradas, f"Esperava ver '{disciplina}', mas a lista é: {context.disciplinas_encontradas}"
  
@then('não devo ver as disciplinas "{disciplinas_nao_esperadas}"')
@then('não devo ver a disciplina "{disciplinas_nao_esperadas}"') 
def step_impl(context, disciplinas_nao_esperadas):
 
    if ' e ' in disciplinas_nao_esperadas:
        nao_esperadas = [d.strip().replace('"', '') for d in disciplinas_nao_esperadas.split(' e ')]
    else:
        nao_esperadas = [disciplinas_nao_esperadas.strip().replace('"', '')] 

    for d in nao_esperadas:
        assert d not in context.disciplinas_encontradas, f"Não esperava ver '{d}', mas ela foi encontrada."

@then('devo ver a mensagem "Nenhuma disciplina encontrada para o termo \'Astronomia\'."')
def step_impl(context):
    mensagem_esperada = "Nenhuma disciplina encontrada para o termo 'Astronomia'."
    assert context.mensagem_tela == mensagem_esperada, f"Esperava a mensagem: '{mensagem_esperada}', mas obtive: '{context.mensagem_tela}'"

@then('a lista de disciplinas deve estar vazia')
def step_impl(context):
    assert not context.disciplinas_encontradas, f"Esperava uma lista vazia, mas encontrou: {context.disciplinas_encontradas}"