from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def before_scenario(context, scenario):
   
    print(f"\n--- Iniciando Cenário: {scenario.name} ---")
 
    try:
        chrome_options = Options()
   
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")

        context.driver = webdriver.Chrome(options=chrome_options)
        context.driver.implicitly_wait(10) 
    except Exception as e:

        print(f"AVISO: O driver do Selenium não pôde ser inicializado. {e}")
        context.driver = None

def after_scenario(context, scenario):

    if 'driver' in context and context.driver is not None:
        context.driver.quit()
    
    print(f"--- Cenário Encerrado: {scenario.name} ---")