from selenium import webdriver

from selenium import webdriver

from selenium.webdriver.chrome.options import Options

from selenium.webdriver.common.by import By

from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.wait import WebDriverWait

from selenium.webdriver.support import expected_conditions

from fake_useragent import UserAgent

import time



options = Options()

options.add_experimental_option('useAutomationExtension', False)

options.add_experimental_option('excludeSwitches', ['enable-automation'])

options.add_experimental_option(

    'prefs', {'profile.managed_default_content_settings.media_stream': 2}

)

options.add_argument('--start-maximized')

options.add_argument('--disable-infobars')

#options.add_argument('--disable-extensions')

options.add_argument('--disable-dev-shm-usage')

options.add_argument('--no-sandbox')

options.add_argument('--window-size=1920,1200')

options.add_argument('--start-fullscreen')

options.add_argument('--mute-audio')

options.add_extension('./ublock.crx')

options.add_argument('--blink-settings=imagesEnabled=false')

options.add_argument('--disable-notifications')

options.add_argument(

    '--disable-features=PreloadMediaEngagementData,MediaEngagementBypassAutoplayPolicies'

)

options.add_argument('--autoplay-policy=user-required')

ua = UserAgent()

user_agent = ua.random

options.add_argument(f"user-agent={user_agent}")



monpilote = webdriver.Chrome(options=options)

print('Chrome démarré')





monpilote.get('https://www.pierreherme.com/')





monbouton = WebDriverWait(monpilote, timeout=6).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="didomi-notice-agree-button"]')))

time.sleep(1)

monbouton.click()





# J'ai changé le XPath de la loupe
loupe = WebDriverWait(monpilote,

timeout=10).until(expected_conditions.element_to_be_clickable((By.XPATH,'//*[@id="ammenu-header-container"]/div/div[2]/div[2]')))



loupe.click()

time.sleep(1)

print('Click Loupe')



pâtisserie = 'Macarons'



# Ici j'ai gardé qu'une zonePatisserie, il y en avait deux



mazonePâtisserie = WebDriverWait(monpilote, timeout=10).until(expected_conditions.presence_of_element_located((By.XPATH,'//*[@id="search"]')))



mazonePâtisserie.send_keys(pâtisserie)

mazonePâtisserie.send_keys(Keys.ENTER)


# Ici j'ai enlevé des boutons cliqués



# J'ai changé le Xpath. Le précédent prenait trop de textes

listZoneMacarons = WebDriverWait(monpilote, timeout=3).until(expected_conditions.presence_of_all_elements_located ((By.XPATH, '//*[@id="layer-product-list"]/div[2]/ol/li[*]/div/div/div[1]/div[1]/strong/a')))



a = []

a.append( ['Produit'])

for x in listZoneMacarons:

  produit = x.text



  if produit != "" : 

      print(produit)



      a.append([produit])



print(a)



# A toi d'ajuster le Xpath des prix

listZonePrix = WebDriverWait(monpilote, timeout=3).until(expected_conditions.presence_of_all_elements_located ((By.XPATH, '//*[@id="layer-product-list"]/div[2]/ol/li[*]//span')))


b = []

b.append( ['Prix'] )

for x in listZonePrix:

  prix = x.text



  if prix != "" : 

      print(prix)

      b.append( [prix] )



print(b)

# Il te restera à fusionner a et b -> c

c = []
for i in range(len(a)):
    x= a[i][0]
    y= b[i][0]
    r= [x,y]
    c.append(r)


import csv

fichier = open( "projetaliciaherve.csv" , "w" )

écrivain = csv.writer( fichier , delimiter="," )

écrivain.writerows(c)

fichier.close()



input("Presser une touche pour quitter...")