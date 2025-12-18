from dotenv import load_dotenv
import os
from groq import Groq

load_dotenv()

def analizar_noticia(titulo, contenido):

    Client = Groq(
        api_key= os.environ.get("GROQ_API_KEY")
    )
    if not Client.api_key:
        raise Exception("La clave API de Groq no está configurada. Por favor, establece la variable de entorno 'GROQ_API_KEY'.")

    chat_completion = Client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": f"""
Title:
{titulo}

Content:
{contenido}

Analyze the following news strictly based on the provided text.
Do not infer, speculate, or add external context.

Produce a concise, tweet-ready output using this exact structure:
[News Title in english]
WHAT WE KNOW:
– Bullet points with only explicitly stated facts.

WHAT IS CLAIMED BUT NOT SOURCED:
– Bullet points with claims mentioned without clear evidence or sources.

WHAT REMAINS UNCONFIRMED:
– Bullet points with uncertainties, open questions, or unresolved points.

Rules:
- Short sentences.
- Neutral tone.
- No adjectives.
- No conclusions.
- No hashtags.
- No emojis.
- Maximum clarity.
- Maximum 280 characters.
- All in english.
-If any section has no content, omit the section entirely.
Do not write placeholders such as "None", "N/A", or similar.
Only include sections that contain at least one bullet point.


"""
            }
        ],
        model="llama-3.3-70b-versatile"
    )

    analisis = chat_completion.choices[0].message.content
    return analisis
