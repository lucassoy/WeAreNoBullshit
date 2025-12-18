from ScrapperPrincipal import obtener_noticia_principal
from ia import analizar_noticia
from tweetTest import crear_tweet

titulo, contenido = obtener_noticia_principal()
analisis = analizar_noticia(titulo, contenido)
crear_tweet(analisis)
print("Tweet creado con éxito.")