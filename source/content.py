"""Textos do site pessoal. Um projeto novo: uma linha em PROJECTS e, se quiser, uma página."""
import math
import re
from collections import namedtuple

ADDRESS = "https://janioanselmo.github.io/"
GITHUB = "https://github.com/janioanselmo/"
Page = namedtuple("Page", "name title description main image", defaults=[""])

PEOPLE = (
    ("GitHub", "https://github.com/janioanselmo"),
    ("LinkedIn", "https://www.linkedin.com/in/janioanselmo/"),
    ("ORCID", "https://orcid.org/0009-0000-3784-0204"),
    ("Lattes", "http://lattes.cnpq.br/7241993755823632"),
)

# nome, endereço, texto em português, texto em inglês, o que é usado
PROJECTS = (
    ("Omphys", "https://janioanselmo.github.io/Omphys/",
     "Simulação multifísica por elementos finitos: o problema é descrito num arquivo de texto.",
     "Multiphysics simulation with finite elements: the problem is described in a text file.", "Python, FEniCSx"),
    ("SearchArticle", "searcharticle.html",
     "Busca artigos científicos em oito bases de uma vez e exporta em CSV e BibTeX.",
     "Searches eight sources of scientific articles at once and exports to CSV and BibTeX.", "Python, Tkinter"),
    ("ISF Analyzer", "isfanalyzer.html",
     "Lê as formas de onda de osciloscópios Tektronix e mede pulsos, oscilação e ressonância.",
     "Reads waveforms of Tektronix oscilloscopes and measures pulses, ringing and resonance.", "Python, Streamlit"),
    ("ScreenChurch", "screenchurch.html",
     "Projeção para igrejas: letras, Bíblia, imagens e vídeos, com prévia antes de ir ao ar.",
     "Projection for churches: lyrics, Bible, pictures and videos, with a preview before going live.", "Python, PyQt5, VLC"),
    ("OrganizeInvoices", "organizeinvoices.html",
     "Lê notas fiscais em PDF, organiza por data e gera uma planilha.",
     "Reads Brazilian invoices in PDF, files them by date and writes a spreadsheet.", "Python"),
)


# Em destaque: imagem, tamanho, descrição nos dois idiomas, botão e endereço do botão
FEATURED = {
    "Omphys": ("omphys.webp", 1056, 660, "Escoamento em torno de um cilindro, calculado no Omphys.", "Flow around a cylinder, computed with Omphys.",
               ("Baixar", "Download"), GITHUB + "Omphys/releases/latest"),
    "ScreenChurch": ("screenchurch.webp", 1366, 800, "Tela do ScreenChurch, com uma letra de exemplo na prévia.", "ScreenChurch window, with example lyrics in the preview.",
                     ("Baixar", "Download"), GITHUB + "ScreenChurchProject/releases/latest"),
    "ISF Analyzer": ("isfanalyzer.webp", 980, 800, "Tela do ISF Analyzer, com um sinal de exemplo.", "ISF Analyzer window, with an example signal.",
                     ("Instalar", "Install"), "isfanalyzer.html#install"),
}


def shot(t, root, name, note, note_en):
    """Tela real do programa, com dados inventados."""
    file, width, height, alt, alt_en, *_ = FEATURED[name]
    return f'''<section aria-labelledby="screen"><h2 id="screen">{t('Na tela', 'On screen')}</h2>
<figure class="shot"><img src="{root}assets/{file}" width="{width}" height="{height}" alt="{t(alt, alt_en)}"><figcaption>{t(note, note_en)}</figcaption></figure></section>
'''

# Programas que partiram do trabalho de outra pessoa: o crédito vai no texto
SHARED = (
    ("ImpedanceAnalyze4294A", GITHUB + "ImpedanceAnalyze4294A",
     "Mede e mostra espectros de impedância com o analisador Keysight 4294A. Parte do ImpedSpec, de Giovani Rech.",
     "Measures and shows impedance spectra with the Keysight 4294A analyzer. Built on ImpedSpec, by Giovani Rech.", "Python, PyQt5"),
    ("YoloCellViabilityDetection", GITHUB + "YoloCellViabilityDetection",
     "Localiza leveduras com e sem azul de metileno em imagens de microscópio, para estimar a viabilidade. TCC de João Henrique Anizelli Godoi na UFSC.",
     "Finds yeast cells with and without methylene blue in microscope images, to estimate viability. Undergraduate thesis of João Henrique Anizelli Godoi at UFSC.", "Python, YOLOv8"),
)

# ano, texto em português, texto em inglês. Tudo está no currículo público
RESEARCH = (
    ("Doutorado", "PhD",
     "Desde 2023, na UFSC. Campos elétricos pulsados em fluxo contínuo para inativar leveduras: modelo por dose elétrica efetiva, conferido com medidas feitas na nossa bancada. Orientação de Daniela Ota Hisayasu Suzuki e coorientação de Guilherme Brasil Pintarelli.",
     "Since 2023, at UFSC. Pulsed electric fields in continuous flow to inactivate yeast: a model based on effective electric dose, checked against measurements from our own bench. Supervised by Daniela Ota Hisayasu Suzuki, with Guilherme Brasil Pintarelli as co-supervisor."),
    ("Mestrado", "Master's",
     "2012 a 2014, na UFSC. Eletroporação de célula única com eletrodo capilar: estudos numéricos dos efeitos elétricos e mecânicos na membrana. <a href='https://repositorio.ufsc.br/handle/123456789/194053'>Ler a dissertação</a>.",
     "2012 to 2014, at UFSC. Electroporation of a single cell with a capillary electrode: numerical studies of the electrical and mechanical effects on the membrane. <a href='https://repositorio.ufsc.br/handle/123456789/194053'>Read the dissertation</a> (in Portuguese)."),
)
PAPERS = (
    ("2027", 'An Educational Impedance Spectroscopy Platform Using ADALM2000 and Digital Lock-In Detection. Rosa, Franco, Anselmo, Pintarelli. <em>IEEE ICIT 2027</em>, Florianópolis ({accepted}).'),
    ("2027", '<a href="https://doi.org/10.1016/j.bioelechem.2026.109415">Electroporation memory and cumulative transport in yeast cells: Refining the asymptotic model for multi-pulse protocols</a>. Rodrigues, Guedert, Anselmo, Willrich, Pintarelli, Suzuki. <em>Bioelectrochemistry</em>, v. 173, art. 109415.'),
    ("2026", '<a href="https://doi.org/10.1021/acsomega.6c08327">Differential Glycation-Associated Fluorescence of Human and Bovine Serum Albumin by Glucose and Fructose: Comparative Evaluation and Modulation by Betulinic Acid</a>. Zaniboni, Zeferino, Anselmo, Suzuki, Pedrosa, Silva. <em>ACS Omega</em>, v. 11, n. 49, p. 77144–77158.'),
    ("2026", '<a href="https://doi.org/10.3390/engproc2026163017">Electrical Impedance Spectroscopy Study of Bubble-Associated Interfacial Changes in Physiological Saline Solution Under DC Excitation</a>. Anselmo, Ferreira, González Cuevas, dos Santos, Nicoluzzi, Pintarelli, Suzuki. <em>Engineering Proceedings</em> (ECSA-13), v. 163, art. 17.'),
    ("2026", '<a href="https://doi.org/10.21203/rs.3.rs-11272859/v1">Modeling Yeast Cell Viability in Continuous-Flow Pulsed Electric Field Treatment</a>. Anselmo, Antônio Júnior, Rodrigues, Pintarelli, Suzuki. <em>Research Square</em>, preprint.'),
    ("2026", '<a href="https://doi.org/10.5281/zenodo.25166744">Omphys: open, modular and verified multiphysics simulation from a declarative model file</a>. Anselmo J., Antônio Júnior, Anselmo T., Pintarelli, Suzuki. <em>Zenodo</em>, preprint.'),
    ("2025", '<a href="https://doi.org/10.1109/LANANO68466.2025.11512299">Sensing Nanopores on Yeast Cells via Pulsed Electric Fields</a>. Silva, Anselmo, Dal Pont, Willrich, Medeiros, Pintarelli, Suzuki. <em>IEEE LANANO 2025</em>, Cuzco, p. 89–94.'),
    ("2025", '<a href="https://doi.org/10.1109/LANANO68466.2025.11512620">Numerical Modeling of PEF Effect on the Action Potential produced by Nanoscale Protein Channels in the Plasma Membrane of Excitable Spherical Cells during Electropermeabilization</a>. Cuevas, Pinto, Bongiolo, Dal Pont, Anselmo, Andrade, Suzuki. <em>IEEE LANANO 2025</em>, Cuzco, p. 147–151.'),
    ("2016", '<a href="https://journals.riverpublishers.com/index.php/ACES/article/view/10085">Membrane Conductance Analysis on Single-cell Electroporation with Electrolyte-filled Capillary</a>. Anselmo, Ramos, Marques, Silva, Suzuki. <em>Applied Computational Electromagnetics Society Journal</em>, v. 31, n. 6, p. 684–691.'),
    ("2015", '<a href="https://doi.org/10.1111/aor.12333">Numerical Model of Dog Mast Cell Tumor Treated by Electrochemotherapy</a>. Suzuki, Anselmo, de Oliveira, Freytag, Rangel, Marques, Ramos. <em>Artificial Organs</em>, v. 39, n. 2, p. 192–197.'),
    ("2014", '<a href="https://www.alice.cnptia.embrapa.br/handle/doc/999572">Computational approach of the homeostatic turnover of memory B cells</a>. Castro, Fronza, Anselmo. <em>International Journal of Engineering Research and Applications</em>, v. 4, n. 9, p. 117–130.'),
    ("2014", '<a href="https://www.alice.cnptia.embrapa.br/handle/doc/990390">A Blower-Like Approach to Predict the Effectiveness of Vaccines in a TB Dynamic</a>. Fronza, Anselmo, Marques, Pintarelli, Castro. <em>International Journal of Engineering Research and Applications</em>, v. 4, n. 6, p. 233–238.'),
    ("2014", 'In silico system for early diagnosis of diabetes mellitus complications by using dynamic pupillometry and heart rate variability. Fronza, Anselmo, Marques. <em>BIOMAT 2014</em>, Poznan.'),
    ("2014", '<a href="http://www.canal6.com.br/cbeb/2014/artigos/cbeb2014_submission_397.pdf">Estudos Numéricos dos Influentes Parâmetros da Eletroporação Através de Microcapilares Estirados</a>. Anselmo, Suzuki, Marques. <em>XXIV Congresso Brasileiro de Engenharia Biomédica</em>, Uberlândia, p. 1341–1344.'),
)
# Selecionadas: as de primeiro autor e a mais recente em revista. As outras abrem em "ver todas"
SELECTED = ("bioelechem.2026.109415", "rs.3.rs-11272859", "engproc2026163017", "ACES/article/view/10085")


def kind(t, text):
    """Tipo da publicação, pelo lugar em que saiu."""
    if "preprint" in text:
        return "Preprint"
    meeting = any(word in text for word in ("IEEE ICIT", "IEEE LANANO", "BIOMAT 2014", "Congresso Brasileiro", "ECSA-13"))
    return t("Congresso", "Conference") if meeting else t("Revista", "Journal")


def paper(t, year, text):
    """Uma publicação, com o nome do autor do site em destaque."""
    marked = re.sub(r"Anselmo J\.|Anselmo(?! T\.)", lambda name: f"<b>{name[0]}</b>", text.replace("{accepted}", t("aceito", "accepted")))
    return f'<div><dt>{year}</dt><dd>{marked} <span class="kind">{kind(t, text)}</span></dd></div>'


PATENTS = (
    ("2026", "BioSpec V1, programa de computador, com Rosa, Franco, Suzuki e Pintarelli. Pedido de registro BR512026009613-8, no INPI.",
     "BioSpec V1, computer program, with Rosa, Franco, Suzuki and Pintarelli. Registration request BR512026009613-8, at the Brazilian patent office."),
    ("2026", "Sistema eletrônico de eletroporação baseado em excitação ressonante, com Pintarelli, Antônio Júnior e Suzuki. BR 10 2026 023491-5, depositado pela UFSC.",
     "Electronic electroporation system based on resonant excitation, with Pintarelli, Antônio Júnior and Suzuki. BR 10 2026 023491-5, filed by UFSC."),
    ("2025", "Medição de volume por ultrassom, em tempo real, em caminhões de resíduos líquidos, com Antônio Júnior. BR 10 2025 001160 3, no INPI.",
     "Real-time volume measurement by ultrasound in liquid waste trucks, with Antônio Júnior. BR 10 2025 001160 3, at the Brazilian patent office."),
)
PATH = (
    ("2009", "Fundador e diretor de P&amp;D da <a href='https://ensatecnologia.github.io/'>ENSA Tecnologia</a>, em Palhoça. Projeto eletrônico dos equipamentos, da placa ao programa.",
     "Founder and R&amp;D director of <a href='https://ensatecnologia.github.io/en/index.html'>ENSA Tecnologia</a>, in Palhoça, Brazil. Electronic design of the equipment, from the board to the program."),
    ("2018", "Especialização em gestão empresarial, na Faculdade Municipal de Palhoça.", "Graduate certificate in business management, Faculdade Municipal de Palhoça."),
    ("2015", "Tecnólogo em Sistemas de Telecomunicações, no IFSC.", "Technologist degree in Telecommunication Systems, IFSC."),
    ("2011", "Engenharia Elétrica, com ênfase em Telemática, na UNISUL.", "Electrical Engineering, with emphasis on Telematics, UNISUL."),
    ("2001", "Técnico em Telecomunicações, no IFSC.", "Technical course in Telecommunications, IFSC."),
)
TEACHING = (
    ("Aulas", "Classes", "Estágio de docência em Laboratório de Transdutores, na UFSC, em 2012 e 2025. Minicurso de processamento de sinais biomédicos em 2013.",
     "Teaching assistant in the Transducers Laboratory at UFSC, in 2012 and 2025. Short course on biomedical signal processing in 2013."),
    ("Bancas", "Examining boards", "Sete bancas de TCC entre 2014 e 2026, na UFSC e no IFSC.", "Seven undergraduate thesis boards from 2014 to 2026, at UFSC and IFSC."),
    ("Revisão de artigos", "Peer review", "American Medical Informatics Association (AMIA), 2013 e 2014; CLAWAR 2026; IEEE LASCAS 2026 e 2027.", "American Medical Informatics Association (AMIA), 2013 and 2014; CLAWAR 2026; IEEE LASCAS 2026 and 2027."),
)


def brand(root):
    return "Jânio Anselmo"


def tabs(t):
    return (("index", "index.html", t("Início", "Home")),
            ("omphys", "https://janioanselmo.github.io/Omphys/", "Omphys"),
            ("searcharticle", "searcharticle.html", "SearchArticle"),
            ("isfanalyzer", "isfanalyzer.html", "ISF Analyzer"),
            ("screenchurch", "screenchurch.html", "ScreenChurch"),
            ("organizeinvoices", "organizeinvoices.html", "OrganizeInvoices"))


def links():
    return "".join(f'<li><a href="{url}">{name}</a></li>' for name, url in PEOPLE)


def footer(t, root):
    return f"""<div><p class="foot-brand">Jânio Anselmo</p>
<p>{t('Engenheiro eletricista, CREA/SC 074576-3', 'Electrical engineer, Brazil')}</p></div>
<div><h2>{t('Contato', 'Contact')}</h2><ul>{links()}</ul></div>
<div><h2>{t('Este site', 'This site')}</h2>
<p>{t('Sem cookies, sem rastreadores e sem nada carregado de outros servidores.', 'No cookies, no trackers, nothing loaded from other servers.')}
{t('Fonte', 'Typeface')}: Red Hat, <a href="{root}assets/OFL.txt">SIL Open Font License</a>.</p></div>"""


def scope(t):
    """Pulso retangular cuja subida e descida oscilam e se amortecem: a curva é calculada, não desenhada."""
    def ring(x):
        return 0 if x < 0 else 1 - math.exp(-x / 20) * math.cos(2 * math.pi * x / 14)
    points = " ".join(f"{x},{170 - 95 * (ring(x - 110) - ring(x - 300)):.1f}" for x in range(0, 481))
    grid = "".join(f"M{x},0V240" for x in range(60, 480, 60)) + "".join(f"M0,{y}H480" for y in range(40, 240, 40))
    return f"""<figure class="scope"><svg viewBox="0 0 480 240" aria-hidden="true"><path class="grid-line" d="{grid}"/><path class="trace" d="M{points}"/></svg>
<figcaption>{t('Pulso com oscilação amortecida, calculado para esta página: o tipo de sinal que o ISF Analyzer mede.',
  'Pulse with damped ringing, computed for this page: the kind of signal that ISF Analyzer measures.')}</figcaption></figure>"""


def art(name):
    """Um desenho pequeno do que cada programa faz."""
    ring = lambda x: 0 if x < 0 else 1 - math.exp(-x / 14) * math.cos(2 * math.pi * x / 11)
    if name == "Omphys":            # malha de elementos finitos com um furo
        rim = [(160 + 24 * math.cos(a * math.pi / 6), 59 + 24 * math.sin(a * math.pi / 6)) for a in range(12)]
        out = [(230, 59), (230, 92), (195, 104), (160, 104), (125, 104), (90, 92), (90, 59), (90, 26), (125, 14), (160, 14), (195, 14), (230, 26)]
        path = "".join(f"M{a:.0f},{b:.0f}L{c},{d}L{rim[(k + 1) % 12][0]:.0f},{rim[(k + 1) % 12][1]:.0f}" for k, ((a, b), (c, d)) in enumerate(zip(rim, out)))
        shape = "M" + "L".join(f"{a},{b}" for a, b in out) + "Z"
        body = f'<path class="g" d="{shape}"/><path class="s" d="{path}"/><path class="l" d="{shape}"/><circle class="w" cx="160" cy="59" r="24"/>'
    elif name == "SearchArticle":   # lista de artigos e lupa
        body = "".join(f'<rect class="w" x="92" y="{y}" width="112" height="22" rx="4"/><path class="s" d="M100,{y + 8}h{w}M100,{y + 14}h40"/>' for y, w in ((18, 78), (48, 62), (78, 84)))
        body += '<circle class="w" cx="212" cy="66" r="19"/><path class="l" d="M226,80l16,16"/><path class="s" d="M203,66h18M212,57v18"/>'
    elif name == "ISF Analyzer":    # forma de onda com medida
        points = " ".join(f"{x},{76 - 34 * (ring(x - 110) - ring(x - 200)):.1f}" for x in range(60, 262))
        body = f'<path class="s" d="M60,14v96M60,110h202M110,10v100M200,10v100"/><path class="l" d="M{points}"/><path class="l" d="M114,12h82M119,8l-5,4l5,4M191,8l5,4l-5,4" style="stroke-width:1.4"/>'
    elif name == "ScreenChurch":    # telão com letra sobre o vídeo
        body = '<rect class="w" x="92" y="16" width="136" height="76" rx="5"/><path class="g" d="M94,90l34,-34l24,20l30,-32l44,46z"/><path class="l" d="M122,42h76M134,54h52"/><path class="s" d="M160,92v12M138,104h44"/>'
    elif name == "OrganizeInvoices":  # notas soltas viram planilha
        body = "".join(f'<rect class="w" x="{x}" y="{y}" width="40" height="52" rx="3"/><path class="s" d="M{x + 7},{y + 12}h26M{x + 7},{y + 20}h20M{x + 7},{y + 28}h26"/>' for x, y in ((72, 38), (82, 30), (92, 22)))
        body += '<path class="l" d="M148,58h22M163,51l8,7l-8,7"/><rect class="w" x="186" y="26" width="66" height="64" rx="3"/><path class="s" d="M186,42h66M186,58h66M186,74h66M208,26v64M230,26v64"/><rect class="g" x="186" y="26" width="66" height="16"/>'
    elif name == "ImpedanceAnalyze4294A":  # arco de Nyquist
        arc = " ".join(f"{160 - 62 * math.cos(a * math.pi / 20):.1f},{94 - 62 * math.sin(a * math.pi / 20):.1f}" for a in range(21))
        body = f'<path class="s" d="M76,14v80h172"/><path class="l" d="M{arc}"/>' + "".join(f'<circle class="f" r="3" cx="{160 - 62 * math.cos(a * math.pi / 20):.1f}" cy="{94 - 62 * math.sin(a * math.pi / 20):.1f}"/>' for a in range(2, 20, 3))
    else:                           # células localizadas na imagem
        body = "".join(f'<ellipse class="{c}" cx="{x}" cy="{y}" rx="13" ry="10"/><rect class="s" x="{x - 18}" y="{y - 15}" width="36" height="30"/>' for x, y, c in ((104, 38, "w"), (150, 78, "f"), (190, 34, "w"), (224, 82, "w")))
    return f'<div class="art"><svg viewBox="0 0 320 118" aria-hidden="true">{body}</svg></div>'


def flow(t):
    """Leveduras passam entre dois eletrodos e recebem os pulsos."""
    cells = "".join(f'<ellipse class="{c}" cx="{x}" cy="{y}" rx="11" ry="8"/>' for x, y, c in
                    ((42, 104, "w"), (74, 126, "w"), (108, 100, "w"), (182, 122, "g"), (222, 102, "g"), (262, 126, "g"), (338, 104, "f"), (378, 124, "f"), (424, 106, "f")))
    label = t("Esquema: o líquido com leveduras passa entre dois eletrodos, que aplicam os pulsos, e sai tratado.",
              "Diagram: the liquid with yeast flows between two electrodes, which apply the pulses, and leaves treated.")
    return f"""<figure class="scope art"><svg viewBox="0 0 480 220" role="img" aria-label="{label}">
<path class="g" d="M10,80H470V146H10Z"/><path class="l" d="M10,80H470M10,146H470"/>
<rect class="f" x="156" y="66" width="140" height="14" rx="3"/><rect class="f" x="156" y="146" width="140" height="14" rx="3"/>
<path class="s" d="M176,84v58M200,84v58M226,84v58M250,84v58M276,84v58"/>{cells}
<path class="l" d="M226,66V46M186,40h12v-22h14v22h16v-22h14v22h16v-22h14v22h12"/>
<text x="296" y="34">{t('pulsos', 'pulses')}</text><text x="306" y="176">{t('eletrodos', 'electrodes')}</text>
<text x="14" y="176">{t('entrada', 'inlet')}</text><text x="466" y="176" text-anchor="end">{t('saída', 'outlet')}</text>
<path class="l" d="M200,200h80M272,194l8,6l-8,6"/></svg><figcaption>{t('Esquema, fora de escala.', 'Diagram, not to scale.')}</figcaption></figure>"""


def home(t, root):
    def cards(items):
        return '<div class="cards">' + "".join(
            f'<article class="card">{art(name)}<div class="in"><h3><a href="{url}">{name}</a></h3><p>{t(pt, en)}</p><span class="tag">{tag}</span></div></article>'
            for name, url, pt, en, tag in items) + "</div>"

    def featured():
        items = {item[0]: item for item in PROJECTS}
        blocks = ""
        for name, (file, width, height, alt, alt_en, label, link) in FEATURED.items():
            _, url, pt, en, tag = items[name]
            blocks += (f'<article class="card feature"><img src="{root}assets/{file}" width="{width}" height="{height}" alt="{t(alt, alt_en)}">'
                       f'<div class="in"><h3>{name}</h3><p>{t(pt, en)}</p><span class="tag">{tag}</span>'
                       f'<p class="actions"><a class="button" href="{link}" aria-label="{t(*label)} {name}">{t(*label)}</a>'
                       f'<a class="button quiet" href="{url}" aria-label="{t("Conhecer", "Learn about")} {name}">{t("Conhecer", "Learn more")}</a></p></div></article>')
        return f'<div class="cards">{blocks}</div>'

    def section(name, body, soft=""):
        return f'<section{soft and " class=soft"} aria-labelledby="{name}"><h2 id="{name}">{title[name]}</h2>{body}</section>'

    def years(items, style="years"):
        return f'<dl class="{style}">' + "".join(f"<div><dt>{year}</dt><dd>{text}</dd></div>" for year, text in items) + "</dl>"

    parts = (("projects", t("Em destaque", "Featured")), ("research", t("Pesquisa", "Research")), ("papers", t("Publicações", "Publications")),
             ("patents", t("Patentes e registros", "Patents and registrations")), ("more", t("Outros programas", "Other programs")), ("path", t("Trajetória", "Background")),
             ("teaching", t("Ensino e avaliação", "Teaching and review")), ("cv", t("Currículo", "Résumé")))
    title = dict(parts)
    study = "".join(f"<div><h3>{t(a, b)}</h3><p>{t(pt, en)}</p></div>" for a, b, pt, en in RESEARCH)
    patents = "".join(f'<article class="panel"><p class="year">{year}</p><p>{t(pt, en)}</p></article>' for year, pt, en in PATENTS)
    teaching = "".join(f'<article class="panel"><h3>{t(a, b)}</h3><p>{t(pt, en)}</p></article>' for a, b, pt, en in TEACHING)
    more = [item for item in PROJECTS + SHARED if item[0] not in FEATURED]
    chosen = [item for key in SELECTED for item in PAPERS if key in item[1]]
    others = [item for item in PAPERS if item not in chosen]
    assert len(chosen) == len(SELECTED), chosen
    show = lambda items: '<dl class="years">' + "".join(paper(t, *item) for item in items) + "</dl>"
    papers = (f'<p class="sub">{t("Selecionadas", "Selected")}</p>{show(chosen)}<details><summary>{t(f"Ver as outras {len(others)}", f"See the other {len(others)}")}</summary>{show(others)}</details>')
    cv = lambda language: f"{GITHUB}CurriculumVitae/blob/main/Janio-Anselmo-CV-{language}.pdf"
    facts = "".join(f"<li><strong>{number}</strong><span>{text}</span></li>" for number, text in (
        (len(PAPERS), t("publicações", "publications")), (len(PATENTS), t("patentes e registros", "patents and registrations")),
        (len(PROJECTS + SHARED), t("programas abertos", "open programs")), (2009, t("ano em que fundou a ENSA", "founded ENSA Tecnologia"))))
    return f"""<section class="head"><div><div class="who"><img class="portrait" src="{root}assets/janio.webp" width="320" height="320" alt="{t('Retrato de Jânio Anselmo', 'Portrait of Jânio Anselmo')}"><div><h1>Jânio Anselmo</h1>
<p class="role">{t('Engenheiro eletricista, mestre e doutorando na UFSC', 'Electrical engineer, MSc and PhD student at UFSC, Brazil')}</p></div></div>
<p class="lead">{t('Projeto equipamentos eletrônicos, pesquiso campos elétricos pulsados e faço programas de código aberto.',
  'I design electronic equipment, study pulsed electric fields and write open-source programs.')}</p>
<p class="actions"><a class="button" href="{cv(t('PT-BR', 'EN'))}">{t('Currículo (PDF)', 'Résumé (PDF)')}</a><a class="button quiet" href="#papers">{t('Publicações', 'Publications')}</a></p>
<ul class="links">{links()}</ul></div>
{flow(t)}</section>
<ul class="facts">{facts}</ul>
<nav class="jump" aria-label="{t('Nesta página', 'On this page')}">{"".join(f'<a href="#{name}">{label}</a>' for name, label in parts)}</nav>
{section("projects", featured())}
{section("research", f'<div class="split"><div>{study}</div>{scope(t)}</div>', "soft")}
{section("papers", papers)}
{section("patents", f'<div class="cards three">{patents}</div>', "soft")}
{section("more", cards(more))}
{section("path", years(((t("desde ", "since ") + year if year == "2009" else year, t(pt, en)) for year, pt, en in PATH), "line"), "soft")}
{section("teaching", f'<div class="cards three">{teaching}</div>')}
{section("cv", f"""<p class="actions"><a class="button" href="{cv('PT-BR')}">{t('Em português (PDF)', 'In Portuguese (PDF)')}</a>
<a class="button quiet" href="{cv('EN')}">{t('Em inglês (PDF)', 'In English (PDF)')}</a></p>""", "soft")}"""


# Ícones de linha, em uma grade de 24 por 24.
ICONS = {
    "join": "M9 4a6 6 0 1 0 0 12a6 6 0 0 0 0-12M15 8a6 6 0 1 1-6 6",
    "alert": "M12 4l9 16H3zM12 10v5M12 17.500v.1",
    "export": "M5 14v6h14v-6M12 15V4M8 8l4-4l4 4",
    "check": "M6 3h9l4 4v14H6zM9 13l2.500 2.500L16 11",
    "wave": "M3 12h4l2-7l4 14l3-9l1.500 2H21",
    "chart": "M4 4v16h16M8 16v-4M12 16V8M16 16v-6",
    "compare": "M3 16c3 0 3-9 6-9s3 9 6 9s3-5 6-5M3 12h18",
    "power": "M12 3v9M7 6.500a8 8 0 1 0 10 0",
    "book": "M4 5c3-1 6-1 8 1c2-2 5-2 8-1v14c-3-1-6-1-8 1c-2-2-5-2-8-1zM12 6v14",
    "text": "M5 6h14M5 10h14M5 14h9M5 18h6",
    "image": "M3 5h18v14H3zM3 16l5-5l4 4l3-3l6 5M16 9v.1",
    "layers": "M12 4l9 5l-9 5l-9-5zM3 14l9 5l9-5",
    "screen": "M3 5h18v11H3zM9 20h6M12 16v4",
    "save": "M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6",
    "scan": "M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4M7 12h10",
    "sheet": "M4 4h16v16H4zM4 9h16M4 14.500h16M10 4v16",
}


def cards(items, icons):
    """Funções: ícone, nome e explicação."""
    icons = icons.split()
    assert len(icons) == len(items), icons
    return '<div class="functions">' + "".join(
        f'<article><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="{ICONS[i]}"/></svg><h3>{name}</h3><p>{text}</p></article>'
        for i, (name, text) in zip(icons, items)) + "</div>"


def specs(pairs):
    return '<dl class="specs">' + "".join(f"<div><dt>{name}</dt><dd>{text}</dd></div>" for name, text in pairs) + "</dl>"


def opening(t, title, lead, repository, tag, picture, caption=""):
    caption = f"<figcaption>{caption}</figcaption>" if caption else ""
    return f"""<section class="head product-head"><div><p class="tag">{tag}</p><h1>{title}</h1>
<p class="lead">{lead}</p>
<p class="actions"><a class="button" href="#install">{t('Instalar', 'Install')}</a>
<a class="button quiet" href="{GITHUB}{repository}">{t('Código no GitHub', 'Code on GitHub')}</a></p></div>
<figure class="scope">{picture}{caption}</figure></section>"""


def install(t, needs, repository, start, after):
    return f"""<section aria-labelledby="install"><h2 id="install">{t('Instalar', 'Install')}</h2>
<p class="intro">{needs}</p>
<pre tabindex="0"><code><span class="prompt">&gt;</span> git clone {GITHUB}{repository}
<span class="prompt">&gt;</span> cd {repository}
<span class="prompt">&gt;</span> pip install -r requirements.txt
<span class="prompt">&gt;</span> {start}</code></pre>
<p class="intro">{after}</p></section>"""


def searcharticle(t, root):
    sources = (
        ("OpenAlex, Crossref", t("Metadados, DOI e licenças de todas as áreas", "Metadata, DOI and licences from every field")),
        ("PubMed, Europe PMC", t("Literatura biomédica", "Biomedical literature")),
        ("arXiv", t("Preprints, com PDF direto", "Preprints, with direct PDF")),
        ("DOAJ, CORE", t("Periódicos e repositórios de acesso aberto", "Open-access journals and repositories")),
        ("Semantic Scholar", t("Artigos por relevância; sem chave própria, costuma recusar por limite de uso",
                               "Articles by relevance; without a key of your own it often refuses for rate limits")))
    does = (
        (t("Junta os repetidos", "Joins duplicates"),
         t("O mesmo artigo em várias bases aparece uma vez, com o PDF aberto quando alguma delas tem.",
           "The same article from several sources shows once, with the open PDF when any of them has it.")),
        (t("Diz o que faltou", "Says what is missing"),
         t("A base que não respondeu aparece no rodapé, com o motivo. Uma busca incompleta nunca parece completa.",
           "A source that did not answer is named in the footer, with the reason. An incomplete search never looks complete.")),
        (t("Exporta para a sua referência", "Exports to your references"),
         t("CSV que o Excel abre com acentos e BibTeX com chaves únicas, na ordem da tela.",
           "CSV that Excel opens with accents, and BibTeX with unique keys, in the order on screen.")),
        (t("Confere o PDF", "Checks the PDF"),
         t("O arquivo só é salvo se for mesmo um PDF completo.", "The file is only saved when it is a complete PDF.")))
    return f"""{opening(t, "SearchArticle", t('Uma busca, oito bases de artigos científicos. Filtre por ano e autor, baixe os PDFs abertos e exporte a lista.',
  'One search, eight sources of scientific articles. Filter by year and author, download open PDFs and export the list.'), "SearchArticle",
  t('busca científica', 'scientific search'), art("SearchArticle"))}
<section aria-labelledby="screen"><h2 id="screen">{t('Na tela', 'On screen')}</h2>
<figure class="shot"><img src="{root}assets/searcharticle.webp" width="1098" height="658" alt="{t('Janela do SearchArticle com campos de palavra-chave, ano e autor, oito bases marcadas e a tabela de artigos encontrados.', 'SearchArticle window with keyword, year and author fields, eight sources ticked and the table of articles found.')}">
<figcaption>{t('Busca real de 28/12/2026: “electroporation”, autor Kotnik, de 2010 a 2020. Vieram 35 artigos.', 'A real search on 28 December 2026: “electroporation”, author Kotnik, 2010 to 2020. It found 35 articles. The program is also in English.')}</figcaption></figure></section>
<section aria-labelledby="does"><h2 id="does">{t('O que ele faz', 'What it does')}</h2>{cards(does, "join alert export check")}</section>
<section aria-labelledby="sources"><h2 id="sources">{t('Onde ele busca', 'Where it looks')}</h2>{specs(sources)}</section>
{install(t, t('Precisa do Python 3.10 ou mais novo e do Git.', 'It needs Python 3.10 or newer, and Git.'),
  "SearchArticle", "python searchArticle.py",
  t('Licença MIT. O programa não envia o seu e-mail a nenhuma base, a não ser que você o informe.',
    'MIT licence. The program sends your e-mail to no source unless you provide it.'))}"""


def ringdown(label):
    """Oscilação amortecida com as cristas e a envoltória no lugar calculado."""
    decay, period, start = 260, 118, 90
    omega = 2 * math.pi / period
    wave = lambda x: 0 if x < start else math.exp(-(x - start) / decay) * math.sin(omega * (x - start))
    y = lambda value: 190 - 175 * value
    line = " ".join(f"{x},{y(wave(x)):.1f}" for x in range(0, 1001, 2))
    # Crista: derivada nula. As seguintes vêm uma por período.
    first = start + math.atan(omega * decay) / omega
    crests = [first + n * period for n in range(6)]
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y(wave(x)):.1f}" r="9" style="fill:var({"--thread" if n > 2 else "--paper"});stroke:var(--ink);stroke-width:3"/>'
                   for n, x in enumerate(crests))
    fit = lambda x: wave(crests[3]) * math.exp(-(x - crests[3]) / decay)
    envelope = " ".join(f"{x:.1f},{y(fit(x)):.1f}" for x in (crests[3] + (crests[5] - crests[3]) * k / 40 for k in range(41)))
    return f"""<svg viewBox="0 0 1000 340" width="1000" height="340" role="img" aria-label="{label}">
<path d="M0,190H1000" style="stroke:var(--rule);stroke-width:2"/>
<path d="M{line}" style="fill:none;stroke:var(--link);stroke-width:4;stroke-linejoin:round"/>
<path d="M{envelope}" style="fill:none;stroke:var(--thread);stroke-width:7"/>{dots}</svg>"""


def isfanalyzer(t, root):
    does = (
        (t("Sinais", "Signals"),
         t("Mostra as curvas e mede cada uma, com a linha de base corrigida.",
           "Shows the curves and measures each one, with the baseline corrected.")),
        (t("Envelope", "Envelope"),
         t("Acha as cristas da oscilação e ajusta o decaimento. Você acrescenta ou retira uma crista com um clique.",
           "Finds the crests of the ringing and fits the decay. You add or remove a crest with a click.")),
        (t("Comparação", "Comparison"),
         t("Põe duas curvas na mesma escala e mede a semelhança, o decaimento e o deslocamento da ressonância.",
           "Puts two curves on the same scale and measures similarity, decay and resonance shift.")),
        (t("Potência", "Power"),
         t("Junta a tensão e a corrente do mesmo pulso e calcula potência e energia, com e sem o desvio de zero.",
           "Pairs the voltage and current of the same pulse and computes power and energy, with and without the offset.")),
        (t("Exportação", "Export"),
         t("Medidas e formas de onda em CSV. As opções que mudam o resultado vão anotadas no arquivo.",
           "Measurements and waveforms in CSV. The options that change the result are recorded in the file.")))
    limits = (
        (t("Canais", "Channels"),
         t("CH1 é lido como tensão e CH2 como corrente. A análise de potência depende dessa ordem.",
           "CH1 is read as voltage and CH2 as current. The power analysis depends on this order.")),
        (t("Ruído", "Noise"),
         t("Com ruído, as últimas cristas podem medir o próprio ruído e alongar o decaimento. Há uma opção para ignorá-las.",
           "With noise, the last crests may measure the noise itself and lengthen the decay. There is an option to ignore them.")),
        (t("Arquivos", "Files"),
         t("Um .ISF com cabeçalho incompleto ou formato binário não previsto pode não abrir.",
           "An .ISF file with an incomplete header or an unexpected binary format may not open.")),
        (t("Idioma", "Language"), t("As telas são só em português.", "The screens are in Portuguese only.")))
    label = t("Oscilação que diminui com o tempo, com seis cristas marcadas; uma curva passa pelas três últimas.",
              "Ringing that fades with time, with six crests marked; a curve passes through the last three.")
    return f"""{opening(t, "ISF Analyzer", t('Abre os arquivos .ISF dos osciloscópios Tektronix e mede pulsos, oscilação e ressonância.',
  'Opens the .ISF files of Tektronix oscilloscopes and measures pulses, ringing and resonance.'), "ISFAnalyzer",
  t('medição', 'measurement'), ringdown(label),
  t('Desenho calculado para esta página, não uma medição. O programa marca as cristas, usa as três últimas, se você não escolher outras, e passa por elas a curva do decaimento.',
    'Drawing computed for this page, not a measurement. The program marks the crests, uses the last three unless you choose others, and runs the decay curve through them.'))}
{shot(t, root, "ISF Analyzer", "Tensão e corrente de um pulso inventado para esta foto.", "Voltage and current of a pulse made up for this picture.")}<section aria-labelledby="does"><h2 id="does">{t('O que ele faz', 'What it does')}</h2>
<p class="intro">{t('Carregue um ou vários arquivos, ou um .ZIP com as pastas do ensaio.', 'Load one or more files, or a .ZIP with the folders of the experiment.')}</p>
{cards(does, "wave chart compare power export")}</section>
<section aria-labelledby="limits"><h2 id="limits">{t('Antes de usar', 'Before you use it')}</h2>{specs(limits)}</section>
{install(t, t('Precisa do Python 3 e do Git. Abre no navegador e roda no seu computador.', 'It needs Python 3 and Git. It opens in the browser and runs on your computer.'),
  "ISFAnalyzer", "streamlit run app.py",
  t('No Windows, depois do <code>git clone</code>, o arquivo <code>run_windows.bat</code> instala o resto e abre o programa. Licença MIT.',
    'On Windows, after <code>git clone</code>, the file <code>run_windows.bat</code> installs the rest and opens the program. MIT licence.'))}"""


def organizeinvoices(t, root):
    does = (
        (t("Lê a nota", "Reads the invoice"),
         t("Tira do PDF a data de emissão, o número, o emitente e o CNPJ, e confere os dígitos do CNPJ.",
           "Takes the issue date, number, issuer and CNPJ (company tax number) from the PDF, and checks the CNPJ digits.")),
        (t("Lê também a imagem", "Reads scans too"),
         t("Nota digitalizada passa pelo leitor de texto do Windows 10 ou 11, no próprio computador, sem internet.",
           "A scanned invoice goes through the text reader of Windows 10 or 11, on the computer itself, with no internet.")),
        (t("Preserva os arquivos", "Keeps your files"),
         t("Os originais são copiados, nunca apagados. Nota repetida não é copiada de novo e nada é sobrescrito.",
           "Originals are copied, never deleted. A repeated invoice is not copied again and nothing is overwritten.")),
        (t("Gera a planilha", "Writes the spreadsheet"),
         t("Um relatório em Excel a cada execução, com os anteriores guardados.",
           "One Excel report per run, with the earlier ones kept.")))
    status = (
        ("OK", t("A data de emissão foi encontrada. Em nota digitalizada, a chave de acesso também confirmou a leitura. O número ou o emitente ainda podem faltar.",
                 "The issue date was found. For a scan, the access key also confirmed the reading. The number or the issuer may still be missing.")),
        ("REVISAR", t("Falta a data, ela é um palpite, ou nada confirma a leitura da imagem. Confira a nota.",
                      "“Review”: the date is missing or a guess, or nothing confirms the reading of the scan. Check the invoice.")),
        ("ERRO", t("Não deu para ler. O arquivo fica onde estava e o motivo vai para o relatório.",
                   "“Error”: it could not be read. The file stays where it was and the reason goes to the report.")))
    tree = t("""Notas/
├── Entrada/        você põe os PDFs aqui
├── Organizadas/
│   ├── 2026/2026-03/
│   │   └── 2026-03-15_NF_1234_EMPRESA_EXEMPLO_001.pdf
│   └── SEM_DATA/   sem data encontrada
└── Relatorios/     planilha e registro de erros""", """Notas/
├── Entrada/        you put the PDFs here
├── Organizadas/
│   ├── 2026/2026-03/
│   │   └── 2026-03-15_NF_1234_EMPRESA_EXEMPLO_001.pdf
│   └── SEM_DATA/   no date found
└── Relatorios/     spreadsheet and error log""")
    return f"""{opening(t, "Organize<wbr>Invoices", t('Lê notas fiscais em PDF, arquiva por ano e mês e gera uma planilha.',
  'Reads Brazilian invoices in PDF, files them by year and month and writes a spreadsheet.'), "OrganizeInvoices",
  t('organização', 'organisation'), art("OrganizeInvoices"))}
<section aria-labelledby="folders"><h2 id="folders">{t('Como as pastas ficam', 'How the folders look')}</h2>
<pre tabindex="0"><code>{tree}</code></pre>
<p class="intro">{t('O nome do arquivo traz a data, o número e o emitente. A empresa e o número acima são inventados.',
  'The file name carries the date, the number and the issuer. The company and number above are made up.')}</p></section>
<section aria-labelledby="does"><h2 id="does">{t('O que ele faz', 'What it does')}</h2>{cards(does, "text scan save sheet")}</section>
<section aria-labelledby="status"><h2 id="status">{t('O que conferir', 'What to check')}</h2>
<p class="intro">{t('Os modelos de nota variam muito, e a leitura pode errar. Por isso cada nota sai com uma situação.',
  'Invoice layouts vary a lot, and the reading can be wrong. That is why each invoice gets a status.')}</p>
{specs(status)}</section>
{install(t, t('Precisa do Python 3 e do Git. Roda no terminal, com mensagens em português.', 'It needs Python 3 and Git. It runs in the terminal, with messages in Portuguese.'),
  "OrganizeInvoices", "python OrganizeInvoices.py",
  t('A primeira execução cria as pastas. Ponha os PDFs em <code>Notas/Entrada</code> e rode de novo. Para ler notas digitalizadas é preciso ter o idioma Português (Brasil) no Windows. Licença MIT.',
    'The first run creates the folders. Put the PDFs in <code>Notas/Entrada</code> and run it again. Reading scans requires the Portuguese (Brazil) language in Windows. MIT licence.'))}"""


def two_screens(t):
    """A prévia já tem o próximo versículo; o telão ainda mostra o atual."""
    def screen(x, name, verse, style):
        text = lambda cx, cy, words, extra="": f'<text x="{cx}" y="{cy}" text-anchor="middle" style="fill:var(--ink);font-size:25px;{extra}">{words}</text>'
        return (f'{text(x + 140, 34, name, "font-weight:700;font-size:29px")}'
                f'<rect x="{x}" y="54" width="280" height="172" style="fill:var(--paper-2);{style}"/>'
                f'<path d="M{x + 170},54v172" style="stroke:var(--ink-2);stroke-width:2;stroke-dasharray:7 6"/>'
                f'{text(x + 85, 132, t("versículo", "verse"))}{text(x + 85, 168, verse, "font-weight:700;font-size:33px")}{text(x + 225, 149, t("vídeo", "video"))}')
    label = t("Duas telas divididas em duas partes. A prévia tem o versículo 17 e o telão ainda mostra o 16. Uma seta, Enviar, vai da prévia ao telão.",
              "Two screens split into two parts. The preview has verse 17 and the output still shows verse 16. An arrow, Send, goes from the preview to the output.")
    return f"""<svg viewBox="0 0 720 232" width="960" height="309" role="img" aria-label="{label}">
{screen(4, t('Prévia', 'Preview'), 17, 'stroke:var(--ink-2);stroke-width:3')}
{screen(436, t('Telão', 'Output'), 16, 'stroke:var(--thread);stroke-width:6')}
<text x="360" y="124" text-anchor="middle" style="fill:var(--ink);font-size:25px">{t('Enviar', 'Send')}</text>
<path d="M302,146H412M396,132l18,14l-18,14" style="fill:none;stroke:var(--ink);stroke-width:4"/></svg>"""


def screenchurch(t, root):
    does = (
        (t("Letras", "Lyrics"),
         t("Guarda as músicas e projeta slide por slide. Linha em branco começa um slide novo. Também importa as músicas do Holyrics.",
           "Keeps the songs and projects them slide by slide. A blank line starts a new slide. It also imports songs from Holyrics.")),
        (t("Bíblia", "Bible"),
         t("Busca e projeta um versículo ou um intervalo, como João 3:16-18.",
           "Finds and projects one verse or a range, such as John 3:16-18.")),
        (t("Imagens e vídeos", "Pictures and videos"),
         t("Cada parte do telão recebe o seu conteúdo. Só se ouve o vídeo que está no telão.",
           "Each part of the output gets its own content. Only the video on the output is heard.")),
        (t("Camadas", "Layers"),
         t("Dois vídeos juntos na mesma parte, com a letra ou o versículo por cima. As setas mudam o texto sem reiniciar os vídeos.",
           "Two videos together in the same part, with the lyrics or the verse over them. The arrow keys change the text without restarting the videos.")),
        (t("Partes do telão", "Parts of the output"),
         t("Divida a tela e teste na parede. O tamanho se ajusta à resolução do projetor.",
           "Split the screen and test it on the wall. The size adapts to the resolution of the projector.")),
        (t("Culto salvo", "Saved service"),
         t("Monte a sequência antes e abra na hora.", "Prepare the sequence beforehand and open it when needed.")))
    limits = (
        (t("VLC", "VLC"), t("Os vídeos usam o VLC de 64 bits, que é instalado à parte.", "Videos use the 64-bit VLC, which is installed separately.")),
        (t("Traduções", "Translations"),
         t("O instalador não traz Bíblia. Em <strong>Bíblia, Importar Bíblia JSON</strong>, você acrescenta as traduções que tem autorização para usar.",
           "The installer has no Bible. In <strong>Bíblia, Importar Bíblia JSON</strong> (import) you add the translations you are allowed to use.")),
        (t("Letras da internet", "Lyrics from the internet"),
         t("A busca de letras precisa de internet e nem sempre consegue carregar o resultado.",
           "The lyrics search needs internet and cannot always load the result.")),
        (t("Idioma", "Language"), t("As telas são só em português.", "The screens are in Portuguese only.")))
    return f"""{opening(t, "ScreenChurch", t('Projeção para igrejas: letras, Bíblia, imagens e vídeos. O público só vê o que você envia ao telão.',
  'Projection for churches: lyrics, Bible, pictures and videos. The audience only sees what you send to the output.'), "ScreenChurchProject",
  t('projeção', 'projection'), two_screens(t),
  t('Esquema, não uma tela do programa. Prepare o próximo conteúdo na prévia; o telão só muda quando você envia.',
    'Diagram, not a screen of the program. Prepare the next content in the preview; the output only changes when you send it.'))}
{shot(t, root, "ScreenChurch", "A letra e as músicas da tela são inventadas.", "The lyrics and songs on the screen are made up.")}<section aria-labelledby="does"><h2 id="does">{t('O que ele faz', 'What it does')}</h2>{cards(does, "text book image layers screen save")}</section>
<section aria-labelledby="limits"><h2 id="limits">{t('Antes de usar', 'Before you use it')}</h2>{specs(limits)}</section>
<section aria-labelledby="install"><h2 id="install">{t('Instalar', 'Install')}</h2>
<p class="intro">{t('Para Windows 10 ou 11 de 64 bits. Instale antes o <a href="https://www.videolan.org/vlc/">VLC de 64 bits</a>. Não precisa de Python nem de administrador.',
  'For 64-bit Windows 10 or 11. Install the <a href="https://www.videolan.org/vlc/">64-bit VLC</a> first. No Python and no administrator rights needed.')}</p>
<p class="actions"><a class="button" href="{GITHUB}ScreenChurchProject/releases/latest">{t('Baixar o instalador', 'Download the installer')}</a></p>
<p class="intro">{t('O instalador não tem assinatura digital, e o Windows pode avisar. O programa distribuído é GPLv3; o código próprio é MIT.',
  'The installer is not digitally signed, so Windows may warn you. The distributed program is GPLv3; the own code is MIT.')}</p></section>"""


PAGES = (
    Page("index", lambda t: t("Jânio Anselmo: engenharia, pesquisa e programas abertos", "Jânio Anselmo: engineering, research and open programs"),
         lambda t: t("Engenheiro eletricista e doutorando na UFSC: campos elétricos pulsados, equipamentos eletrônicos e programas de código aberto.", "Electrical engineer and PhD student at UFSC: pulsed electric fields, electronic equipment and open-source programs."), home, "janio.webp"),
    Page("searcharticle", lambda t: t("SearchArticle: busca de artigos científicos", "SearchArticle: search for scientific articles"),
         lambda t: t("Busca artigos científicos em oito bases de uma vez, com CSV, BibTeX e PDFs abertos.",
                     "Searches eight sources of scientific articles at once, with CSV, BibTeX and open PDFs."), searcharticle, "searcharticle.webp"),
    Page("isfanalyzer", lambda t: t("ISF Analyzer: formas de onda Tektronix", "ISF Analyzer: Tektronix waveforms"),
         lambda t: t("Abre arquivos .ISF de osciloscópios Tektronix e mede pulsos, oscilação e ressonância.",
                     "Opens .ISF files of Tektronix oscilloscopes and measures pulses, ringing and resonance."), isfanalyzer),
    Page("screenchurch", lambda t: t("ScreenChurch: projeção para igrejas", "ScreenChurch: projection for churches"),
         lambda t: t("Projeta letras, Bíblia, imagens e vídeos, com prévia antes de ir ao telão.",
                     "Projects lyrics, Bible, pictures and videos, with a preview before the output."), screenchurch),
    Page("organizeinvoices", lambda t: t("OrganizeInvoices: notas fiscais em ordem", "OrganizeInvoices: invoices in order"),
         lambda t: t("Lê notas fiscais em PDF, arquiva por ano e mês e gera uma planilha.",
                     "Reads Brazilian invoices in PDF, files them by year and month and writes a spreadsheet."), organizeinvoices),
)
