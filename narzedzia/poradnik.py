#!/usr/bin/env python3
"""Generator działu Poradnik (artykuły pod Google i czaty AI).

Artykuły dopisujesz/zmieniasz w liście ARTICLES, potem uruchamiasz z folderu głównego repozytorium:
    python3 narzedzia/poradnik.py
Skrypt zapisze poradnik/<slug>.html, poradnik/index.html, odświeży podstrony zabiegów
(sekcja „Z poradnika”) i sitemap-strony.xml.
"""
import json

import podstrony as P

E = P.E
SITE = P.SITE
AUTHOR = "Aleksandra Krajewska"
AUTHOR_BIO = "ratowniczka medyczna i magister kosmetologii (Collegium Medicum UJ), właścicielka gabinetu Aleksandra Krajewska Studio w Krakowie"

ARTICLES = [
    {
        "slug": "podwojny-podbrodek-jak-sie-pozbyc",
        "date": "2026-11-30",
        "title": "Podwójny podbródek – jak się go pozbyć? Przyczyny i skuteczne metody",
        "description": "Skąd bierze się podwójny podbródek i jak się go pozbyć: co dają ćwiczenia, kiedy pomoże lipoliza iniekcyjna, a kiedy wolumetria brody lub stymulator. Poradnik kosmetologa z Krakowa.",
        "lead": "Podwójny podbródek potrafi pojawić się nawet u szczupłych osób – i często nie znika mimo diety. Zanim wybierzesz metodę, warto ustalić, co jest jego przyczyną, bo od tego zależy, co naprawdę zadziała.",
        "related": ["lipoliza-iniekcyjna-krakow", "wolumetria-twarzy-krakow", "stymulator-tkankowy-krakow"],
        "keywords": ["lipoliz", "podbród", "brody"],
        "sections": [
            ("Skąd się bierze podwójny podbródek?", [
                ("ul", [
                    "<b>genetyka</b> – u niektórych osób tkanka tłuszczowa po prostu lubi gromadzić się pod brodą, niezależnie od wagi,",
                    "<b>nadmiar tkanki tłuszczowej</b> – przy wzroście masy ciała to jedno z pierwszych miejsc, gdzie widać zmianę,",
                    "<b>wiotkość skóry</b> – z wiekiem skóra traci kolagen i napięcie, a kontur szyi i żuchwy się zaciera,",
                    "<b>budowa twarzy</b> – mała lub cofnięta broda sprawia, że okolica pod brodą wygląda na pełniejszą,",
                    "<b>postawa</b> – wysunięta do przodu głowa (np. przy telefonie) pogłębia fałd pod brodą.",
                ]),
            ]),
            ("Najpierw ustal przyczynę", [
                ("p", "Prosty test: chwyć delikatnie palcami skórę pod brodą. Jeśli czujesz wyraźną, miękką „poduszkę” – problemem jest głównie tkanka tłuszczowa. Jeśli chwytasz głównie cienką, luźną skórę – chodzi raczej o utratę napięcia. Często jest to połączenie obu, a do tego dochodzą proporcje twarzy. Dokładnie ocenię to na konsultacji."),
            ]),
            ("Co możesz zrobić sama", [
                ("ul", [
                    "utrzymanie stabilnej wagi – przy nadmiarze kilogramów to podstawa,",
                    "praca nad postawą – głowa nad barkami, telefon na wysokości oczu,",
                    "ćwiczenia mięśni szyi – poprawiają napięcie, ale nie „spalą” tłuszczu z jednego miejsca,",
                    "pielęgnacja szyi tak samo jak twarzy – krem, filtr SPF, składniki wspierające kolagen.",
                ]),
                ("p", "Uczciwie: miejscowej tkanki tłuszczowej nie da się wyćwiczyć ani wymasować. Jeśli przy prawidłowej wadze podbródek wciąż jest, potrzebny jest zabieg."),
            ]),
            ("Lipoliza iniekcyjna – gdy przyczyną jest tłuszcz", [
                ("p", "<a href=\"../lipoliza-iniekcyjna-krakow\">Lipoliza iniekcyjna</a> polega na podaniu preparatu, który rozpuszcza komórki tłuszczowe pod brodą. Organizm stopniowo je usuwa, a przy stabilnej wadze efekt jest długotrwały. Zwykle potrzebna jest seria kilku zabiegów w odstępach kilku tygodni. Przez kilka dni po zabiegu okolica jest opuchnięta – to normalne i świadczy o działaniu preparatu."),
            ]),
            ("Gdy problemem jest wiotka skóra lub proporcje", [
                ("p", "Jeśli tłuszczu jest niewiele, a skóra straciła napięcie, lepiej sprawdzi się <a href=\"../stymulator-tkankowy-krakow\">stymulator tkankowy</a>, który pobudza produkcję kolagenu. Przy małej lub cofniętej brodzie ogromną różnicę daje z kolei <a href=\"../wolumetria-twarzy-krakow\">wolumetria brody lub żuchwy</a> – lepiej zarysowany profil optycznie „wyciąga” okolicę pod brodą. Często najlepszy efekt daje połączenie metod."),
            ]),
            ("Kiedy do lekarza?", [
                ("p", "Przy dużej ilości tkanki tłuszczowej zabiegi iniekcyjne mogą nie wystarczyć – wtedy warto porozmawiać z chirurgiem plastykiem. Jeśli natomiast pod brodą lub na szyi pojawił się nagle obrzęk, guzek albo zgrubienie, które nie wygląda jak zwykły tłuszczyk, najpierw skonsultuj się z lekarzem."),
            ]),
        ],
        "faq": [
            ("Czy ćwiczenia pozbędą się podwójnego podbródka?", "Ćwiczenia poprawiają napięcie mięśni szyi i postawę, ale nie usuną miejscowej tkanki tłuszczowej. Przy podbródku wynikającym z tłuszczu potrzebny jest zabieg, np. lipoliza iniekcyjna."),
            ("Ile zabiegów lipolizy podbródka potrzeba?", "Zwykle seria kilku zabiegów w odstępach kilku tygodni. Liczba ampułek i zabiegów zależy od ilości tkanki tłuszczowej – ustalamy to na konsultacji."),
            ("Czy efekt jest trwały?", "Rozpuszczone komórki tłuszczowe się nie odbudowują, więc przy stabilnej wadze efekt jest długotrwały."),
        ],
    },
    {
        "slug": "opadajacy-owal-twarzy",
        "date": "2026-11-30",
        "title": "Opadający owal twarzy – co pomaga? Zabiegi bez skalpela",
        "description": "Dlaczego owal twarzy opada z wiekiem i jakie zabiegi pomagają: wolumetria policzków i żuchwy, stymulatory tkankowe, wampirzy lifting. Poradnik kosmetologa z Krakowa.",
        "lead": "Rozmyta linia żuchwy, „chomiki” przy brodzie, twarz, która wygląda na zmęczoną – to jedne z najczęstszych powodów, z którymi przychodzą do mnie klientki po 35. roku życia. Dobra wiadomość: w wielu przypadkach da się to poprawić bez skalpela.",
        "related": ["wolumetria-twarzy-krakow", "stymulator-tkankowy-krakow", "wampirzy-lifting-krakow", "lipoliza-iniekcyjna-krakow"],
        "keywords": ["owal", "żuchw", "wolumetr", "plasma"],
        "sections": [
            ("Dlaczego owal twarzy się zmienia?", [
                ("p", "Z wiekiem zmienia się kilka rzeczy naraz. Policzki tracą objętość, przez co tkanki ze środkowej części twarzy „zjeżdżają” w dół i gromadzą się przy linii żuchwy. Skóra produkuje mniej kolagenu i elastyny, więc słabiej trzyma kształt. Zmieniają się nawet kości twarzy – podpory dla tkanek są mniejsze. Efekt: kwadratowy, wyraźny owal z czasem staje się bardziej „trójkątem do góry nogami”."),
            ]),
            ("Jakie zabiegi pomagają?", [
                ("p", "<b><a href=\"../wolumetria-twarzy-krakow\">Wolumetria policzków i żuchwy</a></b> – odbudowuje utracone podpory. Często już samo przywrócenie objętości policzków delikatnie unosi dolną część twarzy, a wolumetria żuchwy wyostrza jej linię."),
                ("p", "<b><a href=\"../stymulator-tkankowy-krakow\">Stymulator tkankowy</a></b> – poprawia jakość i napięcie skóry. Nie zmienia kształtu twarzy, ale sprawia, że skóra lepiej „trzyma” kontur."),
                ("p", "<b><a href=\"../wampirzy-lifting-krakow\">Wampirzy lifting (Plasma Complex)</a></b> – regeneracja z wykorzystaniem czynników wzrostu z Twojej krwi. Poprawia gęstość, koloryt i jędrność skóry."),
                ("p", "<b><a href=\"../lipoliza-iniekcyjna-krakow\">Lipoliza iniekcyjna</a></b> – gdy przy żuchwie lub pod brodą zbiera się tkanka tłuszczowa, która zamazuje kontur."),
            ]),
            ("Najlepiej działa plan, a nie pojedynczy zabieg", [
                ("p", "Opadający owal to zwykle kilka problemów naraz: utrata objętości, słabsza skóra, czasem tłuszczyk. Dlatego najczęściej układam plan łączący 2–3 metody w odpowiedniej kolejności. Właśnie po to jest konsultacja z Beauty Planem – oceniam twarz, proporcje i skórę, a potem rozpisuję, co i kiedy ma sens."),
            ]),
            ("Co możesz zrobić w domu", [
                ("ul", [
                    "codzienny filtr SPF – słońce to jeden z głównych „złodziei” kolagenu,",
                    "pielęgnacja ze składnikami wspierającymi skórę, np. retinoidami (najlepiej po konsultacji),",
                    "sen, nawodnienie i dieta bogata w białko,",
                    "unikanie palenia – bardzo przyspiesza starzenie skóry.",
                ]),
            ]),
            ("Czego zabiegi nie zrobią", [
                ("p", "Uczciwie: przy bardzo dużej wiotkości skóry zabiegi iniekcyjne nie dadzą efektu jak lifting chirurgiczny. W takiej sytuacji powiem Ci o tym wprost na konsultacji – wolę odmówić niż obiecać coś, czego nie da się osiągnąć."),
            ]),
        ],
        "faq": [
            ("Od jakiego wieku warto zadbać o owal twarzy?", "Pierwsze zmiany pojawiają się zwykle po 30.–35. roku życia. Im wcześniej zaczniemy (np. od stymulatorów), tym łatwiej utrzymać dobry kontur."),
            ("Czy efekt będzie naturalny?", "Tak – celem jest wypoczęta, harmonijna twarz, a nie zmiana rysów. Pracuję z Twoimi proporcjami."),
            ("Ile to kosztuje?", "Zależy od planu: pojedyncze okolice wolumetrii kosztują od 699 zł, stymulator tkankowy 990 zł, a kompleksowy plan full face od 1500 zł. Dokładny koszt podam po konsultacji."),
        ],
    },
    {
        "slug": "wampirzy-lifting-efekty-przed-i-po",
        "date": "2026-11-30",
        "title": "Wampirzy lifting – efekty przed i po. Czego się spodziewać?",
        "description": "Jakie efekty daje wampirzy lifting (osocze, fibryna, Plasma Complex), kiedy je widać i jak długo się utrzymują. Zdjęcia przed i po z gabinetu w Krakowie.",
        "lead": "Wampirzy lifting kusi tym, że wykorzystuje wyłącznie Twoją własną krew. Ale jakich efektów można się realnie spodziewać – i kiedy? Opowiem bez marketingowych obietnic.",
        "related": ["wampirzy-lifting-krakow"],
        "keywords": ["osocze", "fibryn", "plasma", "wampir", "autolog"],
        "sections": [
            ("Co wampirzy lifting realnie zmienia?", [
                ("ul", [
                    "<b>koloryt i blask</b> – skóra wygląda na wypoczętą i bardziej promienną,",
                    "<b>gęstość i jędrność</b> – skóra staje się grubsza i lepiej napięta,",
                    "<b>drobne zmarszczki</b> – ulegają spłyceniu,",
                    "<b>cienie i cienka skóra pod oczami</b> – szczególnie przy zastosowaniu fibryny,",
                    "<b>blizny potrądzikowe</b> – stopniowo się spłycają (zwykle potrzebna jest seria).",
                ]),
                ("p", "Czego nie zrobi: nie wypełni utraconej objętości i nie uniesie wyraźnie opadających tkanek. Do tego służą inne zabiegi, np. wolumetria."),
            ]),
            ("Kiedy widać efekty? Oś czasu", [
                ("ul", [
                    "<b>1–3 dni po zabiegu</b> – możliwe zaczerwienienie, grudki, drobne siniaki (szczególnie pod oczami),",
                    "<b>po 1–2 tygodniach</b> – skóra jest wyraźnie bardziej promienna i nawilżona,",
                    "<b>po 4–6 tygodniach</b> – widać poprawę jędrności i gęstości skóry,",
                    "<b>po serii (zwykle 3 zabiegi)</b> – największa, utrwalona zmiana.",
                ]),
                ("p", "Efekt utrzymuje się zwykle kilka–kilkanaście miesięcy. Potem warto wykonywać zabiegi przypominające."),
            ]),
            ("Osocze, fibryna czy Plasma Complex?", [
                ("p", "Osocze sprawdza się przy ogólnej rewitalizacji twarzy, szyi i dekoltu. Fibryna jest gęstsza i dłużej uwalnia czynniki wzrostu – świetnie działa pod oczami. Plasma Complex łączy obie metody i daje najpełniejszy efekt. Więcej o różnicach i cenach przeczytasz na stronie <a href=\"../wampirzy-lifting-krakow\">wampirzy lifting w Krakowie</a>."),
            ]),
            ("Jak uczciwie ocenić efekty przed i po?", [
                ("p", "Zdjęcia porównuj w tym samym świetle, z tej samej odległości i bez makijażu. Efekty wampirzego liftingu narastają stopniowo, dlatego najlepiej zrobić zdjęcie przed pierwszym zabiegiem i po zakończeniu serii. Na co dzień zmiana bywa mniej widoczna dla Ciebie niż dla osób, które dawno Cię nie widziały."),
            ]),
        ],
        "faq": [
            ("Po ilu zabiegach widać efekt?", "Poprawę blasku widać już po pierwszym zabiegu. Najlepsze efekty daje zwykle seria 3 zabiegów co 4–6 tygodni."),
            ("Jak długo utrzymują się efekty?", "Zwykle od kilku do kilkunastu miesięcy, w zależności od organizmu i stylu życia. Później warto wykonać zabieg przypominający."),
            ("Czy po zabiegu będą siniaki?", "Mogą się pojawić, zwłaszcza pod oczami. Zwykle znikają w ciągu kilku dni – warto to uwzględnić, planując ważne wyjścia."),
        ],
    },
    {
        "slug": "wolumetria-twarzy-kwasem-hialuronowym",
        "date": "2026-11-30",
        "title": "Wolumetria twarzy kwasem hialuronowym – przebieg, efekty, trwałość",
        "description": "Na czym polega wolumetria twarzy kwasem hialuronowym, jak wygląda zabieg, ile utrzymuje się efekt i jak uniknąć przerysowania. Poradnik z gabinetu w Krakowie.",
        "lead": "Wolumetria to jeden z zabiegów, które najbardziej odmładzają twarz – pod warunkiem, że jest wykonana z wyczuciem. Wyjaśniam, jak wygląda krok po kroku i na co zwrócić uwagę.",
        "related": ["wolumetria-twarzy-krakow", "modelowanie-ust-krakow"],
        "keywords": ["wolumetr", "policzk", "żuchw", "brody"],
        "sections": [
            ("Czym jest wolumetria?", [
                ("p", "Z wiekiem twarz traci objętość – w policzkach, skroniach, przy żuchwie. Wolumetria polega na uzupełnieniu jej w miejscach, które są naturalnymi „podporami” twarzy. Najczęściej wykorzystuje się do tego kwas hialuronowy – substancję, która naturalnie występuje w skórze. Preparat z czasem stopniowo się wchłania, a w razie potrzeby można go rozpuścić."),
            ]),
            ("Jakie okolice?", [
                ("ul", [
                    "<b>policzki</b> – przywrócenie objętości środkowej części twarzy, efekt odświeżenia i delikatnego uniesienia,",
                    "<b>żuchwa</b> – wyraźniejsza linia żuchwy i owal twarzy,",
                    "<b>broda</b> – lepsze proporcje profilu,",
                    "<b>full face</b> – plan obejmujący kilka okolic, dla spójnego efektu.",
                ]),
                ("p", "Ceny poszczególnych okolic znajdziesz na stronie <a href=\"../wolumetria-twarzy-krakow\">wolumetria twarzy w Krakowie</a>."),
            ]),
            ("Jak wygląda wizyta?", [
                ("ol", [
                    "rozmowa o oczekiwaniach i analiza proporcji twarzy – w spoczynku i podczas mimiki,",
                    "wywiad medyczny i wykluczenie przeciwwskazań,",
                    "znieczulenie miejscowe,",
                    "podanie preparatu igłą lub kaniulą, w małych porcjach, z kontrolą symetrii,",
                    "zalecenia i kontrola efektu po około 2 tygodniach.",
                ]),
            ]),
            ("Ile utrzymuje się efekt?", [
                ("p", "Zwykle od kilku miesięcy do ponad roku. Zależy to od okolicy (miejsca o mniejszej ruchomości utrzymują efekt dłużej), rodzaju preparatu, metabolizmu i stylu życia."),
            ]),
            ("Bezpieczeństwo", [
                ("p", "Wolumetria wymaga dobrej znajomości anatomii twarzy – przebiegu naczyń i warstw tkanek. Dlatego tak ważne są: kwalifikacja do zabiegu, sterylne warunki, certyfikowane preparaty (zawsze pokazuję opakowanie i numer serii) oraz osoba, która wie, jak zareagować w razie powikłań. Moje wykształcenie medyczne i doświadczenie ratownicze dają tu dodatkowy margines bezpieczeństwa."),
            ]),
            ("Jak uniknąć przerysowania?", [
                ("p", "Najczęstszy błąd to „gonienie” objętości – za dużo preparatu w jednym miejscu. Dobra wolumetria jest niewidoczna: ludzie mówią, że wyglądasz na wypoczętą, a nie pytają, co zrobiłaś. Dlatego zaczynam ostrożnie, a efekt w razie potrzeby uzupełniamy na wizycie kontrolnej."),
            ]),
        ],
        "faq": [
            ("Czy wolumetria boli?", "Stosuję znieczulenie, a preparaty zwykle zawierają dodatkowo środek znieczulający. Większość osób odczuwa jedynie niewielki dyskomfort."),
            ("Kiedy widać efekt?", "Od razu po zabiegu, ale ostateczny efekt oceniamy po około 2 tygodniach, gdy zejdzie obrzęk."),
            ("Czy kwas hialuronowy można rozpuścić?", "Tak, w razie potrzeby preparat na bazie kwasu hialuronowego można rozpuścić. To jedna z zalet tej metody."),
        ],
    },
    {
        "slug": "wypadanie-wlosow-u-kobiet-po-40",
        "date": "2026-11-30",
        "title": "Wypadanie włosów u kobiet po 40 – przyczyny i co może pomóc",
        "description": "Dlaczego włosy wypadają po 40. roku życia, jakie badania warto zrobić i jakie zabiegi wspierają porost włosów (osocze, kuracje peptydowe, mezoterapia skóry głowy).",
        "lead": "Więcej włosów na szczotce, cieńszy kucyk, prześwitujący przedziałek – po 40. roku życia wiele kobiet zauważa, że z włosami dzieje się coś niepokojącego. Wyjaśniam, skąd to się bierze i co realnie może pomóc.",
        "related": ["wypadanie-wlosow-krakow"],
        "keywords": ["włos"],
        "sections": [
            ("Ile włosów może wypadać?", [
                ("p", "Utrata około 50–100 włosów dziennie jest normalna – to naturalny cykl ich wymiany. Niepokój powinno budzić wyraźnie większe wypadanie przez dłuższy czas albo widoczne przerzedzenie, np. poszerzający się przedziałek."),
            ]),
            ("Najczęstsze przyczyny po 40", [
                ("ul", [
                    "<b>zmiany hormonalne</b> – w okresie okołomenopauzalnym spada poziom estrogenów, które wspierają wzrost włosów,",
                    "<b>choroby tarczycy</b> – zarówno niedoczynność, jak i nadczynność mogą powodować wypadanie,",
                    "<b>niedobory</b> – zwłaszcza żelaza (niska ferrytyna), witaminy D i B12,",
                    "<b>stres, choroba, zabieg operacyjny, rygorystyczna dieta</b> – wypadanie pojawia się często dopiero 2–3 miesiące po takim zdarzeniu,",
                    "<b>łysienie androgenowe</b> – stopniowe przerzedzanie włosów, zwykle w okolicy przedziałka,",
                    "<b>niektóre leki</b> – warto przejrzeć listę przyjmowanych leków z lekarzem.",
                ]),
            ]),
            ("Kiedy do lekarza i jakie badania?", [
                ("p", "Przy nasilonym lub długotrwałym wypadaniu zacznij od wizyty u lekarza – rodzinnego, dermatologa lub endokrynologa. Najczęściej zleca się podstawowe badania krwi, m.in. morfologię, ferrytynę, TSH (często z fT3 i fT4) oraz witaminę D. O dalszych badaniach, np. hormonalnych, decyduje lekarz. Znalezienie przyczyny jest kluczowe – żaden zabieg nie zadziała w pełni, jeśli organizmowi czegoś brakuje."),
            ]),
            ("Co może pomóc w gabinecie?", [
                ("p", "Zabiegi na skórę głowy wspierają leczenie i pobudzają cebulki do pracy:"),
                ("ul", [
                    "<b>osocze bogatopłytkowe</b> – czynniki wzrostu z Twojej własnej krwi,",
                    "<b>kuracja peptydowa</b> – intensywne wsparcie cebulek i zagęszczenie włosów,",
                    "<b>mezoterapia skóry głowy</b> – preparat z peptydami i witaminami.",
                ]),
                ("p", "Szczegóły i ceny znajdziesz na stronie <a href=\"../wypadanie-wlosow-krakow\">terapia wypadania włosów w Krakowie</a>. Najlepsze efekty daje seria zabiegów – i cierpliwość, bo włosy rosną średnio około 1 cm na miesiąc."),
            ]),
            ("Codzienna pielęgnacja", [
                ("ul", [
                    "dieta z odpowiednią ilością białka, żelaza i zdrowych tłuszczów,",
                    "delikatne mycie i rozczesywanie, unikanie bardzo ciasnych upięć,",
                    "ograniczenie wysokiej temperatury (prostownica, suszarka na gorącym nawiewie),",
                    "regularne stosowanie wcierek zaleconych przez specjalistę.",
                ]),
            ]),
        ],
        "faq": [
            ("Kiedy widać efekty terapii?", "Zwykle najpierw zmniejsza się wypadanie, a nowe, krótkie włosy pojawiają się po kilku miesiącach. To proces wymagający cierpliwości."),
            ("Czy wypadanie po stresie lub chorobie minie samo?", "Często tak – takie wypadanie zwykle ustępuje w ciągu kilku miesięcy. Zabiegi mogą jednak przyspieszyć regenerację, a jeśli wypadanie się przedłuża, warto zrobić badania."),
            ("Czy zabiegi pomogą przy łysieniu hormonalnym?", "Mogą wspierać leczenie, ale nie zastąpią diagnostyki i terapii u lekarza."),
        ],
    },
    {
        "slug": "modelowanie-ust-naturalny-efekt-jak-wybrac-gabinet",
        "date": "2026-11-30",
        "title": "Modelowanie ust z naturalnym efektem – jak wybrać gabinet?",
        "description": "Na co zwrócić uwagę, wybierając gabinet do modelowania ust, żeby efekt był naturalny: kwalifikacje, konsultacja, preparat, czerwone flagi. Poradnik z Krakowa.",
        "lead": "Większość osób, które przychodzą do mnie na modelowanie ust, mówi to samo: „chcę, żeby było ładnie, ale naturalnie”. Oto, na co warto zwrócić uwagę, wybierając gabinet – niezależnie od tego, czy przyjdziesz do mnie, czy gdzie indziej.",
        "related": ["modelowanie-ust-krakow"],
        "keywords": ["ust"],
        "sections": [
            ("Co właściwie znaczy „naturalny efekt”?", [
                ("p", "Naturalne usta to takie, które pasują do reszty twarzy: zachowują jej proporcje, mają wyraźny, ale nie „narysowany” kontur, są nawilżone i symetryczne. Często oznacza to mniej preparatu, niż się spodziewasz. Dobry efekt to taki, po którym słyszysz „świetnie wyglądasz”, a nie „co zrobiłaś z ustami?”."),
            ]),
            ("Na co zwrócić uwagę, wybierając gabinet", [
                ("ul", [
                    "<b>wykształcenie i doświadczenie</b> – zapytaj, kto wykona zabieg i jakie ma przygotowanie,",
                    "<b>konsultacja przed zabiegiem</b> – rozmowa o oczekiwaniach, wywiad medyczny, ocena proporcji,",
                    "<b>przejrzystość preparatu</b> – masz prawo zobaczyć opakowanie i numer serii,",
                    "<b>sterylne warunki</b> i jednorazowe materiały,",
                    "<b>portfolio i opinie</b> – zdjęcia efektów i opinie innych klientek (np. w Google i Booksy),",
                    "<b>wizyta kontrolna</b> i kontakt po zabiegu w razie pytań.",
                ]),
            ]),
            ("Czerwone flagi", [
                ("ul", [
                    "bardzo niska cena odbiegająca od rynku,",
                    "brak wywiadu i pytań o zdrowie,",
                    "namawianie na „więcej mililitrów” wbrew Twoim oczekiwaniom,",
                    "brak informacji o preparacie i o tym, co robić w razie niepokojących objawów.",
                ]),
            ]),
            ("Jak się przygotować do zabiegu?", [
                ("ul", [
                    "przemyśl, co Ci przeszkadza – kształt, symetria, kontur, przesuszenie,",
                    "powiedz o skłonności do opryszczki, chorobach i przyjmowanych lekach,",
                    "nie planuj zabiegu tuż przed ważnym wydarzeniem – najlepiej 2–3 tygodnie wcześniej,",
                    "na kilka dni przed zabiegiem ogranicz alkohol.",
                ]),
            ]),
            ("Jak pracuję ja", [
                ("p", "Jestem ratowniczką medyczną i magistrem kosmetologii (Collegium Medicum UJ). Każde <a href=\"../modelowanie-ust-krakow\">modelowanie ust</a> zaczynam od rozmowy i analizy proporcji twarzy, pracuję ostrożnie i wolę dodać odrobinę na kontroli, niż przesadzić. Jeśli nie wiesz, czy zabieg jest dla Ciebie, zacznij od bezpłatnej konsultacji online."),
            ]),
        ],
        "faq": [
            ("Ile preparatu potrzeba do naturalnego efektu?", "Zwykle niewiele – ilość zależy od anatomii ust i oczekiwań. Przy pierwszym zabiegu zaczynam ostrożnie."),
            ("Czy można poprawić usta po zabiegu w innym gabinecie?", "Tak. Na konsultacji oceniam stan ust i proponuję plan – czasem wystarczy uzupełnienie, a czasem lepiej zacząć od korekty."),
            ("Jak długo utrzymuje się efekt?", "Zwykle od kilku miesięcy do około roku, zależnie od organizmu i ilości preparatu."),
        ],
    },
]

TREATMENT_NAMES = {p["slug"]: p["nav"] for p in P.PAGES}

EXTRA_CSS = """
.author{display:flex;gap:14px;align-items:center;background:var(--bg-alt);border:1px solid var(--line);border-radius:var(--radius);padding:14px 18px;margin:22px 0 8px;font-size:.92rem;color:var(--muted)}
.author img{width:56px;height:56px;border-radius:50%;object-fit:cover;flex-shrink:0}
.author b{color:var(--ink)}
.list{display:grid;gap:16px;margin:28px 0 60px}
.list a{display:block;background:var(--card);border:1px solid var(--line);border-radius:var(--radius);box-shadow:var(--shadow);padding:20px 22px;text-decoration:none;color:inherit}
.list h2{font-size:1.4rem;margin:0 0 6px}.list p{margin:0;color:var(--muted);font-size:.95rem}
"""

NAV = f'<nav class="nav"><div class="wrap"><a class="logo" href="../">Aleksandra Krajewska Studio</a><a class="btn btn-primary" href="{P.BOOKSY}" target="_blank" rel="noopener">Umów wizytę</a></div></nav>'
FOOTER = f'<footer><div class="wrap wide">© Aleksandra Krajewska Studio · ul. Michała Żaka 19/3U, 30-612 Kraków · <a href="tel:{P.PHONE}">{P.PHONE_TXT}</a> · <a href="../poradnik/">Poradnik</a> · <a href="https://www.instagram.com/olakrajevska/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/aleksandrakrajewskastudio/" target="_blank" rel="noopener">Facebook</a></div></footer>'


def head(title, description, url, ld, og_type="article"):
    ld_json = json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c")
    return f"""<!doctype html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(description)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="pl_PL">
<meta property="og:image" content="{SITE}/img/gabinet.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld_json}</script>
<style>{P.CSS}{EXTRA_CSS}</style>
</head>
<body>
{NAV}"""


def render_article(a):
    url = f"{SITE}/poradnik/{a['slug']}"
    sections = "\n".join(
        f"<h2>{E(h)}</h2>\n" + "\n".join(P.render_block(k, c) for k, c in blocks) for h, blocks in a["sections"]
    )
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(ans)}</p></details>" for q, ans in a["faq"])
    related = "".join(f'<li><a href="../{s}">{E(TREATMENT_NAMES[s])}</a></li>' for s in a["related"])
    others = "".join(
        f'<li><a href="{o["slug"]}">{E(o["title"].split(" – ")[0])}</a></li>' for o in ARTICLES if o["slug"] != a["slug"]
    )
    ld = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": a["title"],
            "description": a["description"],
            "datePublished": a["date"],
            "dateModified": a["date"],
            "image": f"{SITE}/img/gabinet.jpg",
            "mainEntityOfPage": url,
            "inLanguage": "pl",
            "author": {"@type": "Person", "name": AUTHOR, "jobTitle": "Kosmetolog, ratownik medyczny", "alumniOf": "Collegium Medicum Uniwersytetu Jagiellońskiego", "url": SITE + "/#o-mnie"},
            "publisher": {"@type": "Organization", "name": "Aleksandra Krajewska Studio", "url": SITE + "/"},
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faq"]],
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Strona główna", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Poradnik", "item": SITE + "/poradnik/"},
                {"@type": "ListItem", "position": 3, "name": a["title"], "item": url},
            ],
        },
    ]
    d = a["date"].split("-")
    date_pl = f"{int(d[2])} {['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca','sierpnia','września','października','listopada','grudnia'][int(d[1]) - 1]} {d[0]}"
    return head(a["title"] + " | Poradnik", a["description"], url, ld) + f"""
<main class="wrap">
  <div class="crumbs"><a href="../">Strona główna</a> / <a href="./">Poradnik</a></div>
  <span class="eyebrow">Poradnik · {date_pl}</span>
  <h1>{E(a['title'])}</h1>
  <p class="lead">{E(a['lead'])}</p>
  <div class="author"><img src="../img/ola.jpg" alt="Aleksandra Krajewska" width="56" height="56"><div>Autorka: <b>{AUTHOR}</b> – {AUTHOR_BIO}.</div></div>
  <article>
{sections}
    <section id="efekty-zabiegu" hidden>
      <h2>Efekty z mojego gabinetu</h2>
      <div class="grid" id="efektyGrid"></div>
      <p><a href="../efekty/">Zobacz wszystkie efekty →</a></p>
    </section>
    <h2>Najczęstsze pytania</h2>
    {faq}
  </article>
  <h2>Zabiegi, o których piszę</h2>
  <ul class="others">{related}</ul>
  <div class="cta">
    <h2>Masz pytania? Porozmawiajmy</h2>
    <p>Umów <b>bezpłatną konsultację online</b> (15 min) – podpowiem, co ma sens w Twoim przypadku. Gabinet: ul. Michała Żaka 19/3U, Kraków, parking przed lokalem.</p>
    <div class="btns"><a class="btn btn-primary" href="{P.BOOKSY}" target="_blank" rel="noopener">Umów się w Booksy</a><a class="btn btn-ghost" href="tel:{P.PHONE}">Zadzwoń: {P.PHONE_TXT}</a></div>
  </div>
  <h2>Inne artykuły</h2>
  <ul class="others">{others}</ul>
  <p class="note">Artykuł ma charakter informacyjny i nie zastępuje porady lekarskiej ani konsultacji przed zabiegiem.</p>
</main>
{FOOTER}
<script>
(async () => {{
  try {{
    const keys = {json.dumps(a['keywords'])};
    const res = await fetch("../efekty/posts.json", {{ cache: "no-cache" }});
    if (!res.ok) return;
    const all = await res.json();
    const posts = all.filter(p => keys.some(k => (p.treatment + " " + p.title).toLowerCase().includes(k))).slice(0, 3);
    if (!posts.length) return;
    const esc = s => String(s).replace(/[&<>"']/g, c => ({{ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }}[c]));
    document.getElementById("efektyGrid").innerHTML = posts.map(p =>
      `<a class="card" href="../efekty/${{esc(p.slug)}}"><img src="../${{esc(p.image)}}" alt="${{esc(p.image_alt)}}" loading="lazy"><div><h3>${{esc(p.title)}}</h3></div></a>`).join("");
    document.getElementById("efekty-zabiegu").hidden = false;
  }} catch (e) {{}}
}})();
</script>
</body>
</html>
"""


def render_index():
    url = f"{SITE}/poradnik/"
    items = "".join(f'<a href="{a["slug"]}"><h2>{E(a["title"])}</h2><p>{E(a["lead"])}</p></a>' for a in ARTICLES)
    ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "Poradnik – medycyna estetyczna i kosmetologia",
        "url": url,
        "hasPart": [{"@type": "Article", "headline": a["title"], "url": f"{SITE}/poradnik/{a['slug']}"} for a in ARTICLES],
    }
    return head(
        "Poradnik – medycyna estetyczna i kosmetologia | Aleksandra Krajewska Studio",
        "Poradnik kosmetologa z Krakowa: podwójny podbródek, opadający owal twarzy, wampirzy lifting, wolumetria, wypadanie włosów, modelowanie ust.",
        url, ld, "website",
    ) + f"""
<main class="wrap">
  <div class="crumbs"><a href="../">Strona główna</a> / Poradnik</div>
  <span class="eyebrow">Poradnik</span>
  <h1>Poradnik</h1>
  <p class="lead">Odpowiadam na pytania, które najczęściej słyszę w gabinecie – rzetelnie i bez marketingowych obietnic.</p>
  <div class="author"><img src="../img/ola.jpg" alt="Aleksandra Krajewska" width="56" height="56"><div>Autorka: <b>{AUTHOR}</b> – {AUTHOR_BIO}.</div></div>
  <div class="list">{items}</div>
</main>
{FOOTER}
</body>
</html>
"""


def main():
    out = P.ROOT / "poradnik"
    out.mkdir(exist_ok=True)
    for a in ARTICLES:
        for s in a["related"]:
            assert s in TREATMENT_NAMES, s
        (out / f"{a['slug']}.html").write_text(render_article(a), encoding="utf-8")
        print("zapisano poradnik/" + a["slug"] + ".html")
    (out / "index.html").write_text(render_index(), encoding="utf-8")
    print("zapisano poradnik/index.html")
    P.main()  # odśwież podstrony zabiegów (sekcja „Z poradnika”) i sitemap-strony.xml


if __name__ == "__main__":
    main()
