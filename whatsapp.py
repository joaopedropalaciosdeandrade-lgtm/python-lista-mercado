from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import urllib.parse
import time


def enviar_whatsapp(mensagem):

    numeros = [
        "5511975408099",
        "551175759729",
        "551171173175",
        "5511973273967"
    ]

    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 40)

    driver.get("https://web.whatsapp.com")

    print("Faça login no WhatsApp Web (caso necessário)...")

    # Espera até o WhatsApp carregar
    wait.until(
        EC.presence_of_element_located((By.ID, "side"))
    )

    print("WhatsApp carregado!")

    for numero in numeros:

        texto = urllib.parse.quote(mensagem)

        driver.get(
            f"https://web.whatsapp.com/send?phone={numero}&text={texto}"
        )

        # Espera o botão Enviar aparecer
        botao = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, '//button[@aria-label="Enviar"]')
            )
        )

        botao.click()

        print(f"Mensagem enviada para {numero}")

        time.sleep(3)

    print("Todos os envios concluídos!")

    driver.quit()