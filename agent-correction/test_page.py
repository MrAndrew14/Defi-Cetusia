from playwright.sync_api import sync_playwright

URL = "https://apprentissage.appli3.projet-voltaire.fr/exercice"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto(URL)
    page.wait_for_load_state("load")
    input("Appuie sur Entrée pour fermer...")
    browser.close()