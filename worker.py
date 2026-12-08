from openai import OpenAI
import requests

openai_client = OpenAI()


def speech_to_text(audio_binary):
    base_url = "https://sn-watson-stt.labs.skills.network"
    api_url = base_url + '/speech-to-text/api/v1/recognize'

    params = {
        'model': 'es-LA_Telephony',
    }

    body = audio_binary

    response = requests.post(api_url, params=params, data=body).json()
    print('speech to text response:', response)

    text = 'null'
    results = response.get('results')
    if results:
        transcripts = [
            result['alternatives'][0]['transcript'].strip()
            for result in results
            if result.get('alternatives')
        ]
        text = ' '.join(transcripts).strip()

    print('recognised text: ', text)
    return text if text else 'null'     


def text_to_speech(text, voice=""):
    base_url = "https://sn-watson-tts.labs.skills.network"
    api_url = base_url + '/text-to-speech/api/v1/synthesize?output=output_text.wav'

    if voice != "" and voice != "default":
        api_url += "&voice=" + voice
    else:
        api_url += "&voice=es-ES_LauraV3Voice"

    headers = {
        'Accept': 'audio/wav',
        'Content-Type': 'application/json',
    }

    json_data = {
        'text': text,
    }

    response = requests.post(api_url, headers=headers, json=json_data)
    print('text to speech response:', response)
    return response.content
    

def openai_process_message(user_message):
    prompt = (
        "Eres un asistente personal amable, claro y directo. Responde siempre en español "
        "y mantén las respuestas concisas (máximo 2 o 3 frases). Puedes responder preguntas, "
        "traducir frases, resumir noticias y dar recomendaciones."
    )

    openai_response = openai_client.chat.completions.create(
        model="gpt-6-luna",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_message}
        ],
        max_completion_tokens=1000
    )
    print("openai response:", openai_response)

    response_text = openai_response.choices[0].message.content
    return response_text
