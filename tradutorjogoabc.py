import random
import speech_recognition as sr
import sounddevice as sd
import numpy as np

from scipy.io.wavfile import write
from difflib import SequenceMatcher

# =========================
# VARIÁVEIS
# =========================

pontuacao = 0
streak = 0
streak_max = 0

palavras_usadas = []

# =========================
# PALAVRAS
# =========================

facil = {
    "gato": "cat",
    "cachorro": "dog",
    "casa": "house",
    "água": "water",
    "sol": "sun",
    "carro": "car",
    "livro": "book",
    "mesa": "table",
    "porta": "door",
    "amigo": "friend",
    "comida": "food",
    "leite": "milk",
    "peixe": "fish",
    "árvore": "tree",
    "lua": "moon",
    "praia": "beach",
    "chuva": "rain",
    "fogo": "fire",
    "roupa": "clothes",
    "sapato": "shoe",
    "caneta": "pen",
    "papel": "paper",
    "flor": "flower",
    "banana": "banana",
    "maçã": "apple",
    "menino": "boy",
    "menina": "girl",
    "família": "family",
    "música": "music",
    "jogo": "game"
}

medio = {
    "computador": "computer",
    "janela": "window",
    "escola": "school",
    "cadeira": "chair",
    "telefone": "telephone",
    "bicicleta": "bicycle",
    "montanha": "mountain",
    "biblioteca": "library",
    "mercado": "market",
    "travesseiro": "pillow",
    "geladeira": "refrigerator",
    "hospital": "hospital",
    "aeroporto": "airport",
    "restaurante": "restaurant",
    "engenheiro": "engineer",
    "professor": "teacher",
    "cientista": "scientist",
    "internet": "internet",
    "programação": "programming",
    "avião": "airplane",
    "helicóptero": "helicopter",
    "fotografia": "photography",
    "desenho": "drawing",
    "supermercado": "supermarket",
    "eletricidade": "electricity",
    "ferramenta": "tool",
    "camiseta": "tshirt",
    "violão": "guitar",
    "fantasma": "ghost",
    "aventura": "adventure"
}

dificil = {
    "desenvolvimento": "development",
    "inteligência": "intelligence",
    "extraordinário": "extraordinary",
    "conhecimento": "knowledge",
    "responsabilidade": "responsibility",
    "possibilidade": "possibility",
    "relacionamento": "relationship",
    "comportamento": "behavior",
    "experiência": "experience",
    "internacional": "international",
    "universidade": "university",
    "tecnologia": "technology",
    "comunicação": "communication",
    "oportunidade": "opportunity",
    "independência": "independence",
    "consciência": "consciousness",
    "aprendizado": "learning",
    "investigação": "investigation",
    "criatividade": "creativity",
    "possessão": "possession",
    "sobrevivência": "survival",
    "personalidade": "personality",
    "impressionante": "impressive",
    "transformação": "transformation",
    "desaparecimento": "disappearance",
    "inacreditável": "unbelievable",
    "competitividade": "competitiveness",
    "cientificamente": "scientifically",
    "desnecessário": "unnecessary",
    "aperfeiçoamento": "improvement"
}

impossivel = {
    "anticonstitucionalissimamente": "anticonstitutionally",
    "pneumoultramicroscopicossilicovulcanoconiose": "pneumonoultramicroscopicsilicovolcanoconiosis",
    "hipopotomonstrosesquipedaliofobia": "hippopotomonstrosesquippedaliophobia",
    "supercalifragilisticexpialidocious": "supercalifragilisticexpialidocious",
    "otorrinolaringologista": "otorhinolaryngologist",
    "inconstitucionalmente": "unconstitutionally",
    "desoxirribonucleico": "deoxyribonucleic",
    "eletroencefalografista": "electroencephalographist",
    "paralelepípedo": "parallelepiped",
    "esternocleidomastoideo": "sternocleidomastoid",
    "ultrassonografia": "ultrasonography",
    "gastroenterologista": "gastroenterologist",
    "encefalomielite": "encephalomyelitis",
    "antidesestabelecimento": "antiestablishment",
    "microeletronicamente": "microelectronically",
    "desproporcionalidade": "disproportionality",
    "extraordinariamente": "extraordinarily",
    "interdisciplinaridade": "interdisciplinarity",
    "eletrodoméstico": "home appliance",
    "incompreensibilidade": "incomprehensibility",
    "caracteristicamente": "characteristically",
    "contrarrevolucionário": "counterrevolutionary",
    "neuropsicofarmacologia": "neuropsychopharmacology",
    "desinstitucionalização": "deinstitutionalization"
}

# =========================
# MENU
# =========================

print("===================================")
print("🎤 SPEAK RIGHT")
print("Aprenda pronúncia em inglês!")
print("===================================")

print("\nEscolha a dificuldade:")
print("1 - Fácil 🤠")
print("2 - Médio 😐")
print("3 - Difícil 😭")
print("5 - Aleatório 🔥")

opcao = input("\n👉 Digite: ")

if opcao == "1":

    palavras = facil
    vidas = 5

elif opcao == "2":

    palavras = medio
    vidas = 4

elif opcao == "3":

    palavras = dificil
    vidas = 3

elif opcao == "4":

    palavras = impossivel
    vidas = 1

elif opcao == "5":

    palavras = {}

    palavras.update(facil)
    palavras.update(medio)
    palavras.update(dificil)

    # adiciona palavras impossíveis várias vezes menos

    for palavra in impossivel:

        if random.randint(1, 12) == 1:

            palavras[palavra] = impossivel[palavra]

    vidas = 5

else:

    print("❌ Opção inválida!")
    exit()

# =========================
# LOOP PRINCIPAL
# =========================

while vidas > 0:

    disponiveis = []

    for palavra in palavras:

        if palavra not in palavras_usadas:

            disponiveis.append(palavra)

    if len(disponiveis) == 0:

        palavras_usadas = []
        disponiveis = list(palavras.keys())

    palavra_pt = random.choice(
        disponiveis
    )

    palavras_usadas.append(
        palavra_pt
    )

    traducao = palavras[palavra_pt]

    print("\n===================================")
    print("📖 Palavra em português:")
    print("➡️", palavra_pt)
    print("===================================")

    input("\n🎙️ Aperte ENTER para gravar...")

    # =========================
    # GRAVAÇÃO
    # =========================

    fs = 44100
    segundos = 3

    print("\n🔴 Gravando...")

    audio = sd.rec(
        int(segundos * fs),
        samplerate=fs,
        channels=1,
        dtype=np.int16
    )

    sd.wait()

    print("✅ Gravação finalizada!")

    write(
        "voz.wav",
        fs,
        audio
    )

    # =========================
    # RECONHECIMENTO
    # =========================

    recognizer = sr.Recognizer()

    try:

        with sr.AudioFile("voz.wav") as source:

            audio_data = recognizer.record(source)

            texto = recognizer.recognize_google(
                audio_data,
                language="en-US"
            ).lower()

        print("\n🗣️ Você disse:", texto)
        print("✅ Tradução correta:", traducao)

        # =========================
        # SIMILARIDADE
        # =========================

        similaridade = SequenceMatcher(
            None,
            texto,
            traducao
        ).ratio()

        porcentagem = round(
            similaridade * 100
        )

        print("📊 Similaridade:", porcentagem, "%")

        # =========================
        # VERIFICAÇÃO
        # =========================

        if similaridade >= 0.6:

            pontos = 10 + streak * 2

            pontuacao += pontos
            streak += 1

            print("\n🎉 CORRETO!")
            print("🔥 Streak:", streak)
            if streak > streak_max:
                streak_max = streak
            print("⭐ +", pontos, "pontos")

        else:

            vidas -= 1
            streak = 0

            print("\n❌ ERRADO!")
            print("💔 Vidas restantes:", vidas)

    except sr.UnknownValueError:

        vidas -= 1
        streak = 0

        print("\n❌ Não consegui entender sua voz!")
        print("💔 Vidas restantes:", vidas)

    except sr.RequestError:

        vidas -= 1
        streak = 0

        print("\n🌐 Erro de conexão!")
        print("💔 Vidas restantes:", vidas)

    except Exception as erro:

        vidas -= 1
        streak = 0

        print("\nErro: ⚠️", erro)
        print("💔 Vidas restantes:", vidas)

# =========================
# FIM DE JOGO
# =========================

print("\n===================================")
print("🏁 FIM DE JOGO")
print("🔥 Streak máximo:", streak_max)
print("⭐ Pontuação final:", pontuacao)
print("===================================")

if pontuacao >= 50:

    print("🏆 Incrível pronúncia!")

elif pontuacao >= 20:

    print("😎 Muito bom!")

else:

    print("📚 Continue praticando!")
