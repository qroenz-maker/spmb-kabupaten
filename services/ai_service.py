from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def tanya_ai(pertanyaan):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"Anda adalah asisten resmi SPMB Kabupaten."},
            {"role":"user","content": pertanyaan}
        ]
    )
    return response.choices[0].message.content
