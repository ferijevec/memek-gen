from PIL import Image, ImageFont, ImageDraw
from flask import Flask, send_file, request

app = Flask(__name__)

def vnosni_HTML():
    HTML = ""
    HTML += '<div style="text-align: center; font-family: Comic Sans MS">'
    HTML += "<h1>Tvoj lasten generator memekov</h1>"
    HTML += "<p>Jaz sem tvoj trustworthy memek generator, zate naredim memek! Samo napiši, kar želiš na sliki kot tekst zgoraj in/ali spodaj, jaz pa to memificiram (ne zamenjaj z mumificiram, tega ne znam)!</p>"
    HTML += '<form method="POST" enctype="multipart/form-data">'
    HTML += 'Tvoja sličica: <input type="file" name="inputImg" required><br><br>'
    HTML += 'Tekst, ki bo na sliki prikazan zgoraj: <input name="txtZgori"><br><br>'
    HTML += 'Tekst, ki bo na sliki prikazan spodaj: <input name="txtSpodi"><br><br>'
    HTML += '<p>Ko si vnesel vsa želena besedila in sliko, pritisni gumb "MEMIFICIRAJ", ki ga težko zgrešiš!</p>'
    HTML += '<img src="/puscicaLevo.png" style="width: 18vw; vertical-align: middle">'
    HTML += '<button style="width: 50vw; aspect-ratio: 2/1; background: red; color: white; font-size: 8vw; font-family: Impact; vertical-align: middle">MEMIFICIRAJ</button>'
    HTML += '<img src="/puscicaDesno.png" style="width: 18vw; vertical-align: middle">'
    HTML += "</form></div>"
    return HTML

def vmesni_HTML():
    HTML = ""
    HTML += '<meta http-equiv="refresh" content="2;url=/memek">'
    HTML += '<div style="text-align: center; font-family: Comic Sans MS">'
    HTML += "<h1>Memificiranje v teku!</h1>"
    HTML += '<p style="font-size: 6px; color: gray">(če si v prekršku, je še čas, da kontaktiraš odvetnika)</p></div>'
    return HTML

def memek_HTML():
    HTML = ""
    HTML += '<div style="text-align: center; font-family: Comic Sans MS">'
    HTML += "<h1>Prikazujem tvoj sveže memificiran memek! Uživaj!</h1>"
    HTML += '<img src="/memek.png" width="500">'
    HTML += '<p style="font-size: 6px; color: gray">Ne uporabljaj za generiranje memekov profesorjev FERI. Pred generiranjem natančno preberite navodilo. O pravnih tveganjih, tožbah in neželenih učinkih na oceno se pred uporabo posvetujte z odvetnikom. Avtor (akad. dr. memizma David Jelen) je orodje predal v javno rabo in za kakršnekoli posledice ne odgovarja.</p></div>'
    return HTML

def popravi_velikost_pisave(img, txtZgori, txtSpodi):
    dolzinaTxt = len(txtZgori)
    if len(txtSpodi) > dolzinaTxt:
        dolzinaTxt = len(txtSpodi)
    if dolzinaTxt <= 25:
        velikostTxt = img.width // 16
    elif dolzinaTxt <= 35:
        velikostTxt = img.width // 20
    else:
        velikostTxt = img.width // 24
    return velikostTxt

def popravi_velikost_slike(img):
    if img.width < 1000:
        img = img.resize((1000, img.height * 1000 // img.width))
    return img

def dodaj_mi_tekst(img, txtZgori, txtSpodi):
    potekstanImg = ImageDraw.Draw(img)
    velikostTxt = popravi_velikost_pisave(img, txtZgori, txtSpodi)
    txt = ImageFont.truetype("/usr/share/fonts/opentype/lobster/lobster.otf", velikostTxt)
    pozZgori = (img.width // 2, 30)
    pozSpodi = (img.width // 2, img.height - 30)
    potekstanImg.text(pozZgori, txtZgori, fill="white", stroke_width=4, stroke_fill="black", font=txt, anchor="mt")
    potekstanImg.text(pozSpodi, txtSpodi, fill="white", stroke_width=4, stroke_fill="black", font=txt, anchor="mb")

def narisi_mi_sliko(inputImg, txtZgori, txtSpodi):
    img = Image.open(inputImg)
    img = img.convert("RGB")
    img = popravi_velikost_slike(img)
    dodaj_mi_tekst(img, txtZgori, txtSpodi)
    img.save("memek.png")

@app.route("/", methods=["GET", "POST"])
def main():
    zeloDolgaSpremenljivkaKiPreveriAliSemUspešnoPrejelTežkoPričakovaniMemekAliPaSeJeMedPostopkomPridobivanjaMemekaPripetilaKakšnaNepričakovanaNapakaZaradiKatereMemekaNisemPrejelInGaPosledičnoTudiNeMoremPrikazati = False
    txtZgori = ""
    txtSpodi = ""
    if request.method == "POST":
        print("Memificiranje v teku (če si v prekršku, je še čas, da kontaktiraš odvetnika)")
        txtZgori = request.form["txtZgori"]
        txtSpodi = request.form["txtSpodi"]
        narisi_mi_sliko(request.files["inputImg"], txtZgori, txtSpodi)
        zeloDolgaSpremenljivkaKiPreveriAliSemUspešnoPrejelTežkoPričakovaniMemekAliPaSeJeMedPostopkomPridobivanjaMemekaPripetilaKakšnaNepričakovanaNapakaZaradiKatereMemekaNisemPrejelInGaPosledičnoTudiNeMoremPrikazati = True
    if zeloDolgaSpremenljivkaKiPreveriAliSemUspešnoPrejelTežkoPričakovaniMemekAliPaSeJeMedPostopkomPridobivanjaMemekaPripetilaKakšnaNepričakovanaNapakaZaradiKatereMemekaNisemPrejelInGaPosledičnoTudiNeMoremPrikazati == True:
        return vmesni_HTML()
    else:
        return vnosni_HTML()

@app.route("/memek")
def memek_spletišče():
    return memek_HTML()

@app.route("/memek.png")
def memek():
    return send_file("memek.png", max_age=0)

@app.route("/puscicaLevo.png")
def puscica_levo():
    return send_file("puscicaLevo.png")

@app.route("/puscicaDesno.png")
def puscica_desno():
    return send_file("puscicaDesno.png")

app.run(host="0.0.0.0")
