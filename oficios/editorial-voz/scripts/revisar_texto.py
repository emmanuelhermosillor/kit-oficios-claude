#!/usr/bin/env python3
"""Cuenta señales de texto de IA en un texto en español.

Uso: python3 revisar_texto.py archivo.txt [vetadas.txt]

Parte del Kit abierto de oficios para Claude (oficio editorial-voz). Licencia MIT.
Se basa en la lista senales-de-texto-ia.md de la misma carpeta.

Hallazgos duros: se corrigen antes de entregar.
Sospechas: las lee una persona; el script no decide.
Ritmo: informa; no decide.
vetadas.txt (opcional): una palabra o frase vetada por renglón, sacada de tu guía de voz.
Corre también sobre tus propios textos (sin IA) para medir tu ritmo y fijar tus metas.

Los umbrales (6 por mil de léxico, variación 0.40, 80 % entre 8 y 20 palabras) son del kit,
sin estudio publicado: ajústalos con tus muestras. Cero hallazgos duros no prueba que un texto
no suene a IA; solo que no tiene estas señales.
Código de salida: 1 si hay hallazgos duros, 0 si no.
"""
import re
import statistics
import sys

ANUNCIAN = [
    r"te escribo (directo|para)", r"voy al grano", r"sin rodeos", r"d[eé]jame (contarte|explicarte)",
    r"lo que sigue es", r"aqu[ií] (va|te va|te dejo)", r"en resumen", r"en pocas palabras",
    r"quiero ser (claro|directo|honesto)", r"la verdad es que",
    r"vale la pena (mencionar|decir)", r"cabe (mencionar|destacar|se[ñn]alar)",
    r"es importante (se[ñn]alar|destacar|mencionar|recordar|notar)", r"conviene (recordar|se[ñn]alar)",
    r"en conclusi[oó]n", r"en definitiva", r"en s[ií]ntesis", r"en suma\b",
]
DUROS = {
    "no es X, es Y": r"\bno\s+(es|son|se trata de|era|fue)\b[^.\n;:]{1,80}?(,|;|:|\.)\s*(es|son|se trata de|sino)\b",
    "negrita a media frase": r"(?<=\w[ ,;:])\*\*[^*\n]+\*\*|\*\*[^*\n]+\*\*(?=[ ,;:]\w)",
    "frase que anuncia": "|".join(ANUNCIAN),
    "charla con el usuario": r"espero que (esto|te|le) (sirva|ayude)|¿(quieres|te gustar[ií]a|deseas) que (te|lo|la|le|ajuste|haga|prepare)|"
                             r"^\s*(claro|por supuesto|aqu[ií] tienes)\b|av[ií]same si|como (modelo|asistente) de (lenguaje|IA)|"
                             r"hasta mi [uú]ltima actualizaci[oó]n",
    "marcador sin llenar": r"\[(nombre|empresa|cliente|fecha|a[ñn]o|ciudad|n[uú]mero|liga|url|x+)[^\]]*\]|\b20\d\d-xx-xx\b|example\.com|insertar[_ ]|utm_source=chatgpt",
}
SOSPECHAS = {
    "no ... sino": r"\bno\b[^.\n]{1,80}\bsino\b",
    "posible lista de tres": r"\b[\wáéíóúñ]+(?: [\wáéíóúñ]+){0,3}, [\wáéíóúñ]+(?: [\wáéíóúñ]+){0,3},? (y|e|o) [\wáéíóúñ]+",
    "título partido por coma": r"^#{0,4}\s*[^,.\n]{3,40}, [^,.\n]{3,40}$",
    "raya de inciso": r" — | – ",
    "admiración (revisa tu guía)": r"[¡!]",
    "emoji (revisa tu guía)": "[\U0001F300-\U0001FAFF☀-➿⭐✅❌]",
    "marca de trabajo sin quitar": r"\[(duda|sin dato|propuesta|supuesto|escribe t[uú])[^\]]*\]",
    "contraste corregido (Y en lugar de X)": r"\b(m[aá]s que|en lugar de|en vez de|lejos de|antes que)\b[^.\n]{1,60},",
    "importancia inflada": r"\b(juega|desempe[ñn]a) un papel\b|\bun antes y un despu[eé]s\b|punto de inflexi[oó]n|huella (imborrable|indeleble)|"
                           r"profundamente arraigad|pone de (manifiesto|relieve)|subraya (la|su) importancia|refleja (una|la) (tendencia|transformaci)|"
                           r"en el (panorama|contexto) actual|marca (un|el) (hito|cambio|inicio)|sienta las bases|un testimonio de|"
                           r"(no|nunca) (ha sido|fue) tan (importante|necesari)",
    "remate en gerundio": r",\s+(reflejando|subrayando|destacando|resaltando|consolidando|fomentando|impulsando|"
                          r"contribuyendo|garantizando|asegurando|evidenciando|demostrando|posicionando|marcando|"
                          r"potenciando|fortaleciendo|permitiendo)\b",
    "evita «es» o «tiene»": r"\b(se erige como|funge como|se posiciona como|sirve como|act[uú]a como|constituye un|representa un|"
                            r"cuenta con|alberga|presume de|se presenta como)\b",
    "relación vaga": r"\b(vinculad[oa]s? (a|con)|asociad[oa]s? (a|con)|en relaci[oó]n con|ligad[oa]s? a|relacionad[oa]s? con)\b",
    "atribución vaga": r"\b(los expertos|los especialistas|diversos (estudios|expertos|autores)|varios (estudios|expertos)|"
                       r"hay quienes|se ha (se[ñn]alado|dicho|demostrado)|seg[uú]n (diversas|varias) fuentes|la evidencia sugiere|"
                       r"muchos coinciden)\b",
    "aviso de cautela": r"con la informaci[oó]n disponible|no (debe|deber[ií]a) (tomarse|leerse|interpretarse|entenderse) como|"
                        r"no (basta|alcanza) por s[ií] (sol[oa]|mism[oa])|no se cuenta con (informaci[oó]n|datos)|"
                        r"los datos disponibles|no (hay que|debe) confundirse con",
    "cierre de retos y futuro": r"a pesar de (estos|los|sus) (retos|desaf[ií]os)|(retos|desaf[ií]os) y (perspectivas|oportunidades)|"
                                r"de cara al futuro|mirando (hacia|al) futuro|el futuro (se ve|luce|es) prometedor",
    "presencia digital": r"presencia (digital|en (las )?redes)( activa| s[oó]lida| fuerte)?",
    "lista con encabezado en negritas": r"^\s*([-*•]|\d+\.)\s*\*\*[^*\n]+\*\*\s*:",
    "título con mayúsculas a la inglesa": r"^#{1,4}\s*(?:[A-ZÁÉÍÓÚÑ][\wáéíóúñ]+\s+(?:(?:de|y|la|el|en|para|con|del|los|las)\s+)?){3,}",
    "comillas inglesas": r"[“”]",
}
LEXICO_IA = [
    "crucial", "fundamental", "clave", "fomentar", "potenciar", "impulsar", "robusto", "panorama",
    "ecosistema", "sinergia", "transformador", "innovador", "integral", "profundizar", "adentrarse", "explorar",
    "navegar", "tapiz", "resaltar", "subrayar", "destacar", "garantizar", "aprovechar", "optimizar", "enriquecer",
    "vibrante", "meticuloso", "multifacético", "sin precedentes", "hoja de ruta", "valioso", "significativo",
    "dinámico", "desbloquear", "elevar", "en el mundo de", "en la era de", "a medida que", "silenciosamente",
    "en silencio", "práctico", "constante", "priorizar", "eco", "resonar", "alinear", "aportar valor",
]


def buscar(patrones, lineas):
    total = 0
    for nombre, patron in patrones.items():
        flags = re.MULTILINE if nombre == "título con mayúsculas a la inglesa" else re.IGNORECASE | re.MULTILINE
        rx = re.compile(patron, flags)
        for n, linea in enumerate(lineas, 1):
            for m in rx.finditer(linea):
                total += 1
                print(f"  [{nombre}] línea {n}: …{linea[max(0, m.start() - 30): m.end() + 30].strip()}…")
    return total


def lexico(texto):
    t = texto.lower()
    hallados = {}
    for w in LEXICO_IA:
        k = len(re.findall(r"\b" + re.escape(w) + r"\w{0,4}\b", t))
        if k:
            hallados[w] = k
    palabras = max(1, len(re.findall(r"\w+", t)))
    return hallados, 1000 * sum(hallados.values()) / palabras, palabras


def ritmo(texto):
    cuerpo = "\n".join(l for l in texto.splitlines() if l.strip() and not l.lstrip().startswith(("#", "|", ">", "-", "*")))
    frases = [f for f in re.split(r"(?<=[.?¿!:;])\s+", cuerpo) if re.findall(r"\w+", f)]
    largos = [len(re.findall(r"\w+", f)) for f in frases]
    if len(largos) < 8:
        return None
    med = statistics.median(largos)
    cv = statistics.pstdev(largos) / max(1, statistics.mean(largos))
    en_banda = sum(1 for x in largos if 8 <= x <= 20) / len(largos)
    signos = {s: cuerpo.count(s) for s in [";", ":", "(", "—", "¿"]}
    return med, cv, en_banda, signos, len(largos)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    try:
        texto = open(sys.argv[1], encoding="utf-8").read()
    except OSError as e:
        sys.exit(f"No pude abrir {sys.argv[1]}: {e.strerror}")
    lineas = texto.splitlines()
    duros = dict(DUROS)
    if len(sys.argv) > 2:
        vetadas = [v.strip() for v in open(sys.argv[2], encoding="utf-8") if v.strip()]
        if vetadas:
            duros["palabra vetada"] = "|".join(r"\b" + re.escape(v) + r"\b" for v in vetadas)
    print("Hallazgos duros")
    d = buscar(duros, lineas)
    print("Sospechas, para lectura")
    s = buscar(SOSPECHAS, lineas)
    hallados, por_mil, palabras = lexico(texto)
    print(f"Léxico de IA: {sum(hallados.values())} en {palabras} palabras ({por_mil:.1f} por mil) · {hallados}")
    if por_mil >= 6:
        print("  [densidad de léxico de IA] 6 o más por mil palabras: leer y cambiar por la palabra llana")
        s += 1
    r = ritmo(texto)
    if r:
        med, cv, en_banda, signos, n = r
        print(f"Ritmo: {n} frases · mediana {med} · variación {cv:.2f} · {en_banda:.0%} entre 8 y 20 palabras · signos {signos}")
        if cv < 0.40 or en_banda > 0.80:
            print("  [ritmo plano] frases casi todas del mismo largo: alternar una larga con una corta")
            s += 1
    print(f"Resumen: {d} hallazgos duros, {s} sospechas, {len(lineas)} líneas revisadas")
    sys.exit(1 if d else 0)


if __name__ == "__main__":
    main()
