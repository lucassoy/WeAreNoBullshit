def obtener_noticia_principal():
    import requests
    from bs4 import BeautifulSoup

    url_principal = "https://es-us.noticias.yahoo.com/estados-unidos/"
    headers = {"User-Agent": "Mozilla/5.0"}

    r = requests.get(url_principal, headers=headers, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    noticia_tag = soup.find(
        "a",
        href=True,
        attrs={"data-ylk": lambda x: x and "cpos:1" in x}
    )
    if not noticia_tag:
        raise Exception("No se encontró la noticia principal")

    noticia_url = noticia_tag["href"]
    if noticia_url.startswith("/"):
        noticia_url = url_principal.rstrip("/") + noticia_url

    r = requests.get(noticia_url, headers=headers, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    titulo = soup.find("h1").get_text(strip=True)

    articulo = soup.find("div", attrs={"data-article-body": "true"})
    parrafos = articulo.find_all("p")

    contenido = "\n".join(
        p.get_text(strip=True)
        for p in parrafos
        if len(p.get_text(strip=True)) > 40
    )

    return titulo, contenido
