import pygame
import sys
import time
import random
import math
import os
from datetime import datetime  

pygame.init()

sirina, visina = 900, 600
prozor = pygame.display.set_mode((sirina, visina))
pygame.display.set_caption("EduKviz - AI & Programiranje")

font = pygame.font.SysFont("arial", 28)
mali_font = pygame.font.SysFont("arial", 22)
veliki_font = pygame.font.SysFont("arial", 42, True)

pitanja = {
    "Python": [
        ("Koja funkcija ispisuje tekst na ekran?", ["print", "echo", "write", "say"], "print"),
        ("Kako se pravi lista u Pythonu?", ["{}", "()", "[]", "<>"], "[]"),
        ("Koji tip podataka predstavlja True ili False?", ["str", "bool", "int", "float"], "bool"),
        ("Kako se definiše funkcija?", ["func", "def", "lambda", "function"], "def"),
        ("Koja je vrijednost izraza 3 * 2 ** 2?", ["6", "8", "12", "16"], "12")
    ],
    "AI": [
        ("Šta označava skraćenica AI?", ["artificial intelligence", "automated input", "auto index", "active intelligence"], "artificial intelligence"),
        ("Koji algoritam koristi nagradu i kaznu?", ["supervised", "unsupervised", "reinforcement learning", "transfer learning"], "reinforcement learning"),
        ("Ko je stvorio Turing test?", ["Elon Musk", "Alan Turing", "Andrew Ng", "Bill Gates"], "Alan Turing"),
        ("Koja biblioteka služi za rad sa podacima u tabelama?", ["NumPy", "TensorFlow", "Pandas", "Matplotlib"], "Pandas"),
        ("Koji model se koristi za obradu jezika?", ["CNN", "Transformer", "Decision Tree", "KNN"], "Transformer")
    ],
    "Web": [
        ("Koji je osnovni jezik za izradu web stranica?", ["Python", "HTML", "C++", "SQL"], "HTML"),
        ("Koji tag definiše link?", ["<a>", "<link>", "<href>", "<url>"], "<a>"),
        ("Koji jezik dodaje dinamiku stranici?", ["CSS", "HTML", "JavaScript", "PHP"], "JavaScript"),
        ("Koji HTTP status znači 'nije pronađeno'?", ["200", "301", "404", "500"], "404"),
        ("Koji framework koristi Python za web?", ["Django", "React", "Laravel", "Angular"], "Django")
    ],
    "Algoritmi": [
        ("Koji algoritam sortira usporedbom susjednih elemenata?", ["Merge sort", "Quick sort", "Bubble sort", "Insertion sort"], "Bubble sort"),
        ("Koja struktura podataka koristi FIFO princip?", ["Stack", "Tree", "Queue", "Graph"], "Queue"),
        ("Koja struktura koristi LIFO princip?", ["Stack", "Queue", "List", "Heap"], "Stack"),
        ("Koji algoritam koristi pivot element?", ["Merge sort", "Quick sort", "Heap sort", "Bubble sort"], "Quick sort"),
        ("Koji algoritam pronalazi najkraći put u grafu?", ["Kruskal", "Prim", "Dijkstra", "Bellman-Ford"], "Dijkstra")
    ]
}


def nacrtaj_gradijent():
    for y in range(visina):
        r = 20 + int(50 * (y / visina))
        g = 30 + int(70 * (y / visina))
        b = 80 + int(120 * (y / visina))
        pygame.draw.line(prozor, (r, g, b), (0, y), (sirina, y))

def prikazi_tekst(tekst, y, font=font, boja=(255, 255, 255), sjena=True):
    if sjena:
        sjena_txt = font.render(tekst, True, (0, 0, 0))
        prozor.blit(sjena_txt, (sirina // 2 - sjena_txt.get_width() // 2 + 2, y + 2))
    prikaz = font.render(tekst, True, boja)
    prozor.blit(prikaz, (sirina // 2 - prikaz.get_width() // 2, y))

def dugme_tekst(tekst, x, y, w, h, aktivno=False):
    boja1 = (0, 140, 255) if aktivno else (60, 60, 100)
    boja2 = (0, 180, 255) if aktivno else (40, 40, 80)
    pygame.draw.rect(prozor, boja1, (x, y, w, h), border_radius=14)
    pygame.draw.rect(prozor, boja2, (x, y, w, h), 3, border_radius=14)
    tekst_render = mali_font.render(tekst, True, (255, 255, 255))
    prozor.blit(tekst_render, (x + (w - tekst_render.get_width()) // 2, y + (h - tekst_render.get_height()) // 2))

def tajmer_krug(preostalo):
    centar = (sirina - 80, 80)
    radius = 40
    pygame.draw.circle(prozor, (100, 100, 150), centar, radius, 5)
    ugao = (preostalo / 15) * 360
    for i in range(int(ugao)):
        rad = math.radians(i - 90)
        x = centar[0] + radius * math.cos(rad)
        y = centar[1] + radius * math.sin(rad)
        pygame.draw.circle(prozor, (0, 200, 255), (int(x), int(y)), 2)

def glavni_meni():
    running = True
    opcije = ["Pokreni kviz", "Uputstva", "Najbolji rezultati", "Izlaz"]  # ✅ DODATO "Najbolji rezultati"
    izbor_index = 0

    while running:
        nacrtaj_gradijent()
        prikazi_tekst("EduKviz", 100, veliki_font, (255, 255, 80))
        prikazi_tekst("AI • Python • Web • Algoritmi", 160, mali_font, (200, 220, 255))

        y = 270
        for i, opcija in enumerate(opcije):
            boja = (255, 255, 100) if i == izbor_index else (220, 220, 220)
            prikaz = veliki_font.render(opcija, True, boja)
            prozor.blit(prikaz, (sirina // 2 - prikaz.get_width() // 2, y))
            y += 70

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    izbor_index = (izbor_index + 1) % len(opcije)
                elif event.key == pygame.K_UP:
                    izbor_index = (izbor_index - 1) % len(opcije)
                elif event.key == pygame.K_RETURN:
                    if opcije[izbor_index] == "Pokreni kviz":
                        return "pokreni"
                    elif opcije[izbor_index] == "Uputstva":
                        prikazi_uputstva()
                    elif opcije[izbor_index] == "Najbolji rezultati":  # ✅ DODATO
                        prikazi_rezultate()
                    elif opcije[izbor_index] == "Izlaz":
                        pygame.quit(); sys.exit()

def prikazi_uputstva():
    running = True
    while running:
        nacrtaj_gradijent()
        prikazi_tekst("📘 Uputstva", 100, veliki_font, (255, 255, 80))
        prikazi_tekst("• Strelice - izbor", 220, mali_font)
        prikazi_tekst("• ENTER - potvrda odgovora", 260, mali_font)
        prikazi_tekst("• ESC - povratak u meni", 300, mali_font)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key in [pygame.K_ESCAPE, pygame.K_RETURN]:
                running = False

def izbor_kategorije():
    running = True
    kategorije = list(pitanja.keys())
    index = 0

    while running:
        nacrtaj_gradijent()
        prikazi_tekst("Izaberi kategoriju:", 120, veliki_font, (255, 255, 90))

        y = 250
        for i, kat in enumerate(kategorije):
            boja = (255, 255, 100) if i == index else (200, 200, 255)
            tekst = font.render(kat, True, boja)
            prozor.blit(tekst, (sirina // 2 - tekst.get_width() // 2, y))
            y += 70

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    index = (index + 1) % len(kategorije)
                elif event.key == pygame.K_UP:
                    index = (index - 1) % len(kategorije)
                elif event.key == pygame.K_RETURN:
                    return kategorije[index]
                elif event.key == pygame.K_ESCAPE:
                    return None

def kviz(kategorija):
    pitanja_lista = pitanja[kategorija]
    rezultat = 0
    indeks = 0
    running = True

    while running and indeks < len(pitanja_lista):
        pit, opcije, tacan = pitanja_lista[indeks]
        random.shuffle(opcije)
        izbor = 0
        pocetak = time.time()

        while True:
            nacrtaj_gradijent()
            prikazi_tekst(f"Kategorija: {kategorija}", 40, mali_font, (200, 220, 255))
            prikazi_tekst(pit, 180, mali_font)

            preostalo = max(0, 15 - int(time.time() - pocetak))
            tajmer_krug(preostalo)

            y = 300
            for i, o in enumerate(opcije):
                dugme_tekst(f"{chr(65+i)}. {o}", sirina//2 - 200, y, 400, 55, i == izbor)
                y += 75

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        izbor = (izbor + 1) % 4
                    elif event.key == pygame.K_UP:
                        izbor = (izbor - 1) % 4
                    elif event.key == pygame.K_RETURN:
                        odgovor = opcije[izbor]
                        tacno = odgovor.lower().strip() == tacan.lower().strip()
                        if tacno:
                            rezultat += 1
                        prikazi_rezultat(pit, tacan, tacno)
                        indeks += 1
                        break
                    elif event.key == pygame.K_ESCAPE:
                        return
            else:
                if preostalo <= 0:
                    prikazi_rezultat(pit, tacan, False)
                    indeks += 1
                    break
                continue
            break

    kraj_ekran(rezultat, len(pitanja_lista))

def prikazi_rezultat(pitanje, tacan, tacno):
    boja = (0, 255, 100) if tacno else (255, 80, 80)
    for i in range(30):
        nacrtaj_gradijent()
        prikazi_tekst(pitanje, 200, mali_font, boja)
        prikazi_tekst(f"Tačan odgovor: {tacan}", 280, font, boja)
        pygame.display.flip()
        time.sleep(0.02)
    time.sleep(1.2)

def kraj_ekran(rezultat, ukupno):
    for alpha in range(0, 255, 8):
        nacrtaj_gradijent()
        s = pygame.Surface((sirina, visina))
        s.set_alpha(alpha)
        s.fill((10, 20, 40))
        prozor.blit(s, (0, 0))
        prikazi_tekst("🏁 Kviz završen!", 200, veliki_font, (255, 255, 90))
        prikazi_tekst(f"Tvoj rezultat: {rezultat}/{ukupno}", 300, font, (200, 220, 255))
        pygame.display.flip()
        time.sleep(0.02)

    prikazi_tekst("Unesi ime za upis u rezultate:", 400, mali_font, (200, 200, 220))
    pygame.display.flip()

    ime = unos_imena()
    if ime:
        upisi_rezultat(ime, rezultat, ukupno)

   

def unos_imena():
    """Traži od korisnika da unese ime prije upisa u rezultate."""
    tekst = ""
    aktivno = True
    while aktivno:
        nacrtaj_gradijent()
        prikazi_tekst("Unesi svoje ime:", 200, font, (255, 255, 90))
        prikazi_tekst(tekst or "_", 260, font, (255, 255, 255))
        prikazi_tekst("(ENTER za potvrdu, ESC za preskok)", 320, mali_font, (200, 200, 220))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return tekst.strip() if tekst.strip() else "Nepoznato"
                elif event.key == pygame.K_ESCAPE:
                    return None
                elif event.key == pygame.K_BACKSPACE:
                    tekst = tekst[:-1]
                else:
                    if len(tekst) < 12 and event.unicode.isprintable():
                        tekst += event.unicode
    return tekst.strip()

def upisi_rezultat(ime, rezultat, ukupno):
    """Upisuje rezultat u scores.txt"""
    with open("scores.txt", "a", encoding="utf-8") as f:
        datum = datetime.now().strftime("%d.%m.%Y %H:%M")
        f.write(f"{ime}|{rezultat}/{ukupno}|{datum}\n")

def prikazi_rezultate():
    """Prikazuje najbolje rezultate."""
    nacrtaj_gradijent()
    prikazi_tekst("🏆 Najbolji rezultati", 100, veliki_font, (255, 255, 90))

    if not os.path.exists("scores.txt"):
        prikazi_tekst("Nema sačuvanih rezultata.", 250, font, (220, 220, 255))
        pygame.display.flip()
        time.sleep(2)
        return

    with open("scores.txt", "r", encoding="utf-8") as f:
        linije = [l.strip() for l in f if "|" in l]

    # Sortiranje po rezultatu (npr. 3/5 = 0.6)
    podaci = []
    for lin in linije:
        dijelovi = lin.split("|")
        if len(dijelovi) == 3:
            ime, rez, datum = dijelovi
            try:
                a, b = rez.split("/")
                proc = int(a) / int(b)
                podaci.append((ime, rez, datum, proc))
            except:
                continue

    podaci.sort(key=lambda x: x[3], reverse=True)
    podaci = podaci[:10]  # samo top 10

    y = 200
    for i, (ime, rez, datum, _) in enumerate(podaci, start=1):
        tekst = f"{i}. {ime} - {rez} ({datum})"
        prikaz = mali_font.render(tekst, True, (230, 230, 250))
        prozor.blit(prikaz, (sirina//2 - prikaz.get_width()//2, y))
        y += 35

    prikazi_tekst("ESC za povratak", 520, mali_font, (200, 200, 220))
    pygame.display.flip()

    cekanje = True
    while cekanje:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                cekanje = False

while True:
    akcija = glavni_meni()
    if akcija == "pokreni":
        kat = izbor_kategorije()
        if kat:
            kviz(kat)
