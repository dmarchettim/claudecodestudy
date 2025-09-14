import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

# ==================================================
# 1. LISTA DE LINKS DOS CANDIDATOS
# ==================================================
links = [
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075143/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075175/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075151/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075160/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075129/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075158/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075149/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075126/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075128/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075150/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075136/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075166/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075154/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075132/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075130/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075139/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075134/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075146/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075172/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075173/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075165/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075169/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075168/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075164/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075127/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075137/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075140/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075148/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075138/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075157/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075123/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075152/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075161/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075163/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075171/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075122/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075167/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075125/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075145/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075162/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075133/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075159/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075170/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075135/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075144/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075142/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075124/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075174/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075155/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075153/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075156/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075141/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002075131/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171014/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171003/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171001/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171017/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170980/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171015/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170973/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170989/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170993/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170969/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171005/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171009/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170987/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170998/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170971/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171002/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170995/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171018/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171004/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170968/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170990/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171011/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170979/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171012/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171007/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170982/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170983/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170997/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170992/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171000/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170984/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171008/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170975/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170972/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171006/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170981/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170999/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170985/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170974/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170996/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170991/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170994/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170970/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170988/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171013/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170976/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171016/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170977/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002392114/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002171010/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170986/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034092/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034109/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034117/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034091/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034098/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034093/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034112/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034114/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034086/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034089/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034133/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034094/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034103/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034120/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034134/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034090/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034118/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034085/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034126/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034083/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034102/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034116/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034104/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034129/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034119/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034097/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034135/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034115/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034111/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034096/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034130/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034084/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034137/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034113/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034128/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034132/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034110/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034106/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034099/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034122/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034105/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034138/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034123/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034101/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034121/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034124/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034087/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034131/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034107/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034136/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034088/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034108/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034095/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034127/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002034100/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161326/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161325/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161317/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161341/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161344/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161331/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161333/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161329/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161345/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161336/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161332/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161322/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161314/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161343/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161321/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161319/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161327/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161315/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161324/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161342/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161339/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161323/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161316/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161340/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161328/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161335/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161338/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161337/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161320/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161330/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161318/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002161334/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181695/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181663/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181670/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181675/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181672/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181690/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181671/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181666/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181698/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181654/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181676/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181689/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181665/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181660/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181674/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181662/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181664/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181687/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181678/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181653/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181688/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181683/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181693/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181668/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181682/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181673/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002377227/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181692/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002377226/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181650/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181655/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181659/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181648/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181691/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181699/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181686/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181651/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181679/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181658/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181681/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181649/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181696/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181677/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002181667/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052127/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052097/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052109/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052130/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052126/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052087/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052131/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052114/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052128/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052105/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052082/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052132/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052085/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052095/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052123/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052094/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052101/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052090/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052125/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052121/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052112/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052108/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052091/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052115/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052089/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052110/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052092/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052116/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052093/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052088/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052118/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052136/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052102/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052106/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052129/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052086/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052098/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052119/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052113/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052103/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052111/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052137/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052084/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052107/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052096/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052122/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170090/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170094/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170095/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170091/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170093/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002170092/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913960/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913951/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913935/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913939/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913958/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913985/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913978/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913955/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913971/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913949/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913963/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913957/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913946/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913962/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913961/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913979/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913944/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913956/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913947/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913977/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913966/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913981/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913943/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913982/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913950/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913937/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913954/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913976/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913932/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913959/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913930/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913938/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913975/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913969/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913933/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913973/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913984/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913953/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913931/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913965/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913968/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913934/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913941/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913970/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913952/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913942/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913948/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913983/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913936/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913964/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913980/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913945/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913972/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001913967/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052100/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052099/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052134/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052135/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052124/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052133/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052083/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002052120/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977585/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977568/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977595/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977604/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977572/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977582/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977607/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977562/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977609/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977577/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977610/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977576/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977588/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977596/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977593/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977614/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977579/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977578/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977602/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977570/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977563/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977583/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977584/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977569/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977565/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977605/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977598/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977567/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977580/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977564/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977590/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977601/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977573/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977592/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977587/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977566/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977581/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977571/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977575/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977574/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977561/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977597/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977606/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977591/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977599/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001977586/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029355/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029371/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029381/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029361/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029354/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029351/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029393/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029384/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029349/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029399/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029379/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029385/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029367/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029397/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029400/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029396/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029356/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029352/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029388/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029358/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029404/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029360/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029376/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029383/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029395/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029359/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029362/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029363/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029365/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029364/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029368/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029350/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029357/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029372/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029394/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029374/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029387/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029377/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029401/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029391/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029392/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029378/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029398/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029389/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029390/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029366/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029380/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029370/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029382/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029386/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029402/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002029375/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881830/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881794/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881806/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881827/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881821/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881795/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881807/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881834/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881796/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881817/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881805/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881835/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881802/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881823/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881793/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881798/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881792/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881811/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881800/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881826/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881808/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001947265/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881810/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881822/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881813/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881797/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881831/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881833/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881828/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881801/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881815/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881824/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881799/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881829/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881832/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881809/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881818/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881819/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881836/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881812/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881803/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881820/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881814/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250001881816/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002064664/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002064661/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002064665/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002064663/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002064660/2024/71072",
"https://divulgacandcontas.tse.jus.br/divulga/#/candidato/SUDESTE/71072/2045202024/250002064662/2024/71072",
     ]

# ==================================================
# 2. INICIAR DRIVER
# ==================================================
def iniciar_driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    return driver

# ==================================================
# 3. FUNÇÃO PARA PEGAR TEXTO POR XPATH
# ==================================================
def get_texto(driver, xpath):
    try:
        return driver.find_element(By.XPATH, xpath).text.strip()
    except NoSuchElementException:
        return None

# ==================================================
# 4. FUNÇÃO PARA RASPAR CANDIDATO
# ==================================================
def raspar_candidato(driver, url):

    driver.get("about:blank")
    driver.get(url)
    time.sleep(1)  # espera inicial Angular renderizar

     # espera o nome do candidato aparecer
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, '//dvg-candidato-header//h2'))
    )
    time.sleep(1)  # angular precisa renderizar

    # esperar cabeçalho do candidato carregar
    try:
        WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, '//dvg-candidato-header')))
    except TimeoutException:
        print("⚠️ Aviso: cabeçalho do candidato não carregou dentro do timeout.")

    time.sleep(0.8)  # pequeno respiro


    # ---- XPaths básicos ----
    nome_xpath = '//dvg-candidato-header//h2'
    numero_candidato_xpath = '//dvg-candidato-header//span/label[4]'
    data_nascimento_xpath = '//dvg-candidato-dados//label[contains(text(), "Data de Nascimento")]/following-sibling::label'
    genero_xpath = '//dvg-candidato-dados//label[contains(text(), "Gênero")]/following-sibling::label'
    raca_xpath = '//dvg-candidato-dados//label[contains(text(), "Raça")]/following-sibling::label'
    ocupacao_xpath = '//dvg-candidato-dados//label[contains(text(), "Ocupação")]/following-sibling::label'
    grau_instrucao_xpath = '//dvg-candidato-dados//label[contains(text(), "Grau de Instrução")]/following-sibling::label'
    estado_civil_xpath = '//dvg-candidato-dados//label[contains(text(), "Estado Civil")]/following-sibling::label'
    partido_xpath = '//dvg-candidato-dados//label[contains(text(), "Partido")]/following-sibling::label'

    # ==== Campo eleito adaptado ====
    #try:
    #    elemento_eleito = driver.find_element(By.CSS_SELECTOR, ".centered.badge.dv-totalizacao.bg-success.ng-star-inserted")
    #    eleito_valor = "Eleito" if elemento_eleito.is_displayed() else 
    #    elemento_eleito = driver.find_element(By.CSS_SELECTOR, ".centered badge dv-totalizacao bg-primary ng-star-inserted")
    #    eleito_valor = "Suplente" if elemento_eleito.is_displayed() else eleito_valor = "Não eleito"
    #except NoSuchElementException:
    #    eleito_valor = "Não eleito"

    #try:
    #    if driver.find_element(By.CSS_SELECTOR, ".centered.badge.dv-totalizacao.bg-success.ng-star-inserted").is_displayed():
    #        eleito_valor = "Eleito"
    #    elif driver.find_element(By.CSS_SELECTOR, ".centered.badge.dv-totalizacao.bg-primary.ng-star-inserted").is_displayed():
    #        eleito_valor = "Suplente"
    #    else:
    #        eleito_valor = "Não eleito"
    #except NoSuchElementException:
    #    eleito_valor = "Suplente-"

        # ==== Campo "eleito" com base na cor do badge ====
    try:
        if driver.find_elements(By.CSS_SELECTOR, ".centered.badge.dv-totalizacao.bg-success"):
            eleito_valor = "Eleito"
        elif driver.find_elements(By.CSS_SELECTOR, ".centered.badge.dv-totalizacao.bg-primary"):
            eleito_valor = "Suplente"
        elif driver.find_elements(By.CSS_SELECTOR, ".centered.badge.dv-totalizacao.bg-danger"):
            eleito_valor = "Não eleito"
        else:
            eleito_valor = "Não identificado"
    except Exception:
        eleito_valor = "Não identificado - exception"


        
    print(eleito_valor)

    # ==== Bens do Candidato ====
    patrimonio_valor = None
    try:
        painel_bens = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, '//mat-expansion-panel-header//label[contains(text(), "Bens do Candidato")]')
            )
        )
        ActionChains(driver).move_to_element(painel_bens).click().perform()

        patrimonio_valor = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.XPATH, '//dvg-canditado-detalhe-dos-bens//span[contains(text(), "Total em Bens")]/following-sibling::span')
            )
        ).text.strip()
    except TimeoutException:
        patrimonio_valor = None

    # ==== Sites do Candidato (Instagram) ====
    instagram_url = None
    try:
        painel_sites = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.XPATH, '//mat-expansion-panel-header//label[contains(text(), "Sites do Candidato")]')
            )
        )
        ActionChains(driver).move_to_element(painel_sites).click().perform()

        sites_elements = WebDriverWait(driver, 10).until(
            EC.visibility_of_all_elements_located(
                (By.XPATH, '//dvg-candidato-sites/ol/li')
            )
        )
        for site in sites_elements:
            texto = site.text.lower()
            if "instagram" in texto:
                instagram_url = texto.split()[-1]
                break
    except TimeoutException:
        instagram_url = None

    # === RECEITAS ===
    receitas_valor = "R$ 0,00"
    try:
        receita_elem = WebDriverWait(driver, 1).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "div.background_blue.receita_prestacao_contas_item p.currency")
            )
        )
        time.sleep(1)  # garante atualização do Angular
        receitas_valor = receita_elem.text.strip()
    except TimeoutException:
        print("⚠️ Nenhuma receita encontrada para este candidato.")


    # ---- Despesas ----
    despesas_valor = "R$ 0,00"
    try:
        despesa_elem = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, "div.background_orange.despesa_prestacao_contas_item p.currency")
            )
        )
        time.sleep(1)
        despesas_valor = despesa_elem.text.strip()
    except TimeoutException:
        print(f"⚠️ Nenhuma despesa encontrada")
    
    print(receitas_valor)
    print(despesas_valor)


    return {
        "nome": get_texto(driver, nome_xpath),
        "numero_candidato": get_texto(driver, numero_candidato_xpath),
        "data_nascimento": get_texto(driver, data_nascimento_xpath),
        "genero": get_texto(driver, genero_xpath),
        "raca": get_texto(driver, raca_xpath),
        "ocupacao": get_texto(driver, ocupacao_xpath),
        "grau_instrucao": get_texto(driver, grau_instrucao_xpath),
        "estado_civil": get_texto(driver, estado_civil_xpath),
        "partido": get_texto(driver, partido_xpath),
        "eleito": eleito_valor,
        "patrimonio": patrimonio_valor,
        "principal_rede": instagram_url,
        "receitas_campanha": receitas_valor,
        "despesas_campanha": despesas_valor,
        "link_candidato": url,
    }

# ==================================================
# 5. LOOP GERAL E SALVAR CSV
# ==================================================
def main():
    driver = iniciar_driver()
    dados = []
    for url in links:
        print(f"🔎 Raspando {url}")
        info = raspar_candidato(driver, url)
        dados.append(info)
        df = pd.DataFrame(dados)
        df.to_csv("candidatos.csv", index=False, encoding="utf-8-sig")
        print("✅ Arquivo gerado: candidatos.csv")

    driver.quit()

    df = pd.DataFrame(dados)
    df.to_csv("candidatos.csv", index=False, encoding="utf-8-sig")
    print("✅ Arquivo gerado: candidatos.csv")

if __name__ == "__main__":
    main()
