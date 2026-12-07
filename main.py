import requests

API_KEY = "812971b5567d8f414cf3206b282f338a"
cidade = "Rio de Janeiro"
link = f"https://api.openweathermap.org/data/2.5/weather?units=metric&q={cidade}&appid={API_KEY}&lang=pt_br"
#units=metric traz as temperaturam em celsius e lang=pt_br traz as info em br
requisicao = requests.get(link)
requisicao_dicionario = requisicao.json()
descricao = requisicao_dicionario['weather'][0]['description']
temperatura = requisicao_dicionario['main']['temp']
print(descricao, temperatura)