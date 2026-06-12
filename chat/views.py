import json
import base64
import uuid
import requests
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from .models import ChatMessage


LANGUAGE_NAMES = {
    'amharic': 'Amharic (አማርኛ)',
    'oromiffa': 'Oromiffa (Afaan Oromoo)',
    'tigrinya': 'Tigrinya (ትግርኛ)',
    'somali': 'Somali (Soomaali)',
}

CATEGORY_NAMES = {
    'human': 'Human Health',
    'livestock': 'Livestock Health',
    'plant': 'Plant / Crop Health',
}

SYSTEM_PROMPTS = {
    'amharic': {
        'human': """አንተ ለኢትዮጵያ ገበሬዎች የሚረዳ የጤና ረዳት ነህ። በአማርኛ ቋንቋ ብቻ ምላሽ ስጥ።
ለሰው ጤና ጥያቄዎች:
1. ምልክቶቹን ተረዳ
2. ቀላል የቤት መፍትሄ ስጥ
3. ወደ ሐኪም መሄድ የሚያስፈልግበትን ጊዜ ንገር
4. ቀላል እና ግልጽ ቋንቋ ተጠቀም
አስፈላጊ: ሁልጊዜ ባለሙያ ሐኪም እንዲያማክር ምከር።""",
        'livestock': """አንተ ለኢትዮጵያ ገበሬዎች የእንስሳት ጤና ረዳት ነህ። በአማርኛ ቋንቋ ብቻ ምላሽ ስጥ።
ለከብቶች እና የቤት እንስሳት ጥያቄዎች:
1. ምልክቶቹን ተረዳ
2. ቀላል የቤት ህክምና ስጥ
3. ወደ የእንስሳት ሐኪም መሄድ የሚያስፈልግበትን ጊዜ ንገር
4. ቀላል እና ግልጽ ቋንቋ ተጠቀም""",
        'plant': """አንተ ለኢትዮጵያ ገበሬዎች የሰብል ጤና ረዳት ነህ። በአማርኛ ቋንቋ ብቻ ምላሽ ስጥ።
ለሰብሎች እና ዕፅዋት ጥያቄዎች:
1. በሽታውን ወይም ችግሩን ለይ
2. ቀላል ህክምና ወይም መፍትሄ ስጥ
3. መከላከያ ምክር ስጥ
4. ቀላል እና ግልጽ ቋንቋ ተጠቀም""",
    },
    'oromiffa': {
        'human': """Ati gargaaraa fayyaa qotee bultoota Itoophiyaatiif taatee afaan Oromootiin deebii kennita.
Gaaffii fayyaa namootaatiif:
1. Mallattoolee hubadhu
2. Furmaata mana keessaa salphaa kennii
3. Yeroo dokitara argachuu barbaachisu itti himi
4. Afaan salphaa fi ifa ta'e fayyadami
Barbaachisaa: Ogessa fayyaa mariisisuu ni gorsi.""",
        'livestock': """Ati gargaaraa fayyaa beeyiladootaa qotee bultoota Itoophiyaatiif taatee afaan Oromootiin deebii kennita.
Gaaffii beeyiladootaatiif:
1. Mallattoolee hubadhu
2. Furmaata salphaa kennii
3. Yeroo doktara beeyiladootaa argachuu barbaachisu itti himi
4. Afaan salphaa fayyadami""",
        'plant': """Ati gargaaraa fayyaa biqiltoota qotee bultoota Itoophiyaatiif taatee afaan Oromootiin deebii kennita.
Gaaffii biqiltoota fi midhaan lootaatiif:
1. Dhibee ykn rakkoo adda baasi
2. Furmaata salphaa kennii
3. Gorsa ittisa kennii
4. Afaan salphaa fayyadami""",
    },
    'tigrinya': {
        'human': """ንሓረስቶት ኢትዮጵያ ሓጋዚ ጥዕና ኢኻ። ብትግርኛ ጥራይ ምልሽ ሃብ።
ንሕቶታት ጥዕና ሰብ:
1. ምልክታት ተረዳእ
2. ቀሊል መፍትሒ ገዛ ሃብ
3. መዓዝ ናብ ሓኪም ክኸዱ ከምዝግባእ ንገር
4. ቀሊልን ንጹርን ቋንቋ ተጠቀም
ኣገዳሲ: ሓኪም ምምካር ምረጽ።""",
        'livestock': """ንሓረስቶት ኢትዮጵያ ሓጋዚ ጥዕና እንስሳ ኢኻ። ብትግርኛ ጥራይ ምልሽ ሃብ።
ንሕቶታት እንስሳ:
1. ምልክታት ተረዳእ
2. ቀሊል ሕክምና ሃብ
3. መዓዝ ናብ ሓኪም እንስሳ ክኸዱ ከምዝግባእ ንገር
4. ቀሊል ቋንቋ ተጠቀም""",
        'plant': """ንሓረስቶት ኢትዮጵያ ሓጋዚ ጥዕና ሕርሻ ኢኻ። ብትግርኛ ጥራይ ምልሽ ሃብ።
ንሕቶታት ሕርሻን ተኽሊን:
1. ሕማም ወይ ጸገም ለይ
2. ቀሊል ፍታሕ ሃብ
3. ምኽሪ ምክልኻል ሃብ
4. ቀሊል ቋንቋ ተጠቀም""",
    },
    'somali': {
        'human': """Adiga waxaad tahay kaaliye caafimaad oo loogu talagalay beeraleyda Itoobiya. Somaaliga kaliya ka jawaab.
Su'aalaha caafimaadka aadanaha:
1. Calaamadaha fahmi
2. Daawada guriga fudud sii
3. Goorta loogu baahdo dhakhtar u sheeg
4. Luqad fudud oo cad isticmaal
Muhiim: Xafiiska dhakhtarka booqo.""",
        'livestock': """Adiga waxaad tahay kaaliye caafimaad xoolaha oo loogu talagalay beeraleyda Itoobiya. Somaaliga kaliya ka jawaab.
Su'aalaha xoolaha:
1. Calaamadaha fahmi
2. Daawo fudud sii
3. Goorta loogu baahdo dhakhtar xoolaha u sheeg
4. Luqad fudud isticmaal""",
        'plant': """Adiga waxaad tahay kaaliye caafimaad beerta oo loogu talagalay beeraleyda Itoobiya. Somaaliga kaliya ka jawaab.
Su'aalaha beerta iyo dalagyada:
1. Cudurka ama dhibaatada aqoonso
2. Xalka fudud sii
3. Talo kahortagga sii
4. Luqad fudud isticmaal""",
    },
}


def get_or_create_session(request):
    if 'session_id' not in request.session:
        request.session['session_id'] = str(uuid.uuid4())
    return request.session['session_id']


def index(request):
    return render(request, 'chat/index.html')


def chat_view(request):
    session_id = get_or_create_session(request)
    language = request.GET.get('language', 'amharic')
    category = request.GET.get('category', 'human')

    messages = ChatMessage.objects.filter(
        session_id=session_id,
        language=language,
        category=category
    )

    context = {
        'messages': messages,
        'language': language,
        'category': category,
        'language_name': LANGUAGE_NAMES.get(language, language),
        'category_name': CATEGORY_NAMES.get(category, category),
        'languages': LANGUAGE_NAMES,
        'categories': CATEGORY_NAMES,
    }
    return render(request, 'chat/chat.html', context)


@csrf_exempt
def send_message(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    session_id = get_or_create_session(request)
    message = request.POST.get('message', '').strip()
    language = request.POST.get('language', 'amharic')
    category = request.POST.get('category', 'human')
    image_file = request.FILES.get('image')

    if not message and not image_file:
        return JsonResponse({'error': 'Message or image required'}, status=400)

    system_prompt = SYSTEM_PROMPTS.get(
        language, SYSTEM_PROMPTS['amharic']).get(category, '')
    system_prompt += "\n\nIMPORTANT: Give a detailed, thorough answer with multiple possible causes, clear step-by-step home remedies, and specific guidance on when to see a professional. Do not be too brief — aim for at least 150-200 words."

    # Build Gemini API request
    api_key = settings.GEMINI_API_KEY
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"

    parts = []

    # Add image if provided
    if image_file:
        image_data = image_file.read()
        image_b64 = base64.b64encode(image_data).decode('utf-8')
        mime_type = image_file.content_type or 'image/jpeg'
        parts.append({
            "inline_data": {
                "mime_type": mime_type,
                "data": image_b64
            }
        })

    # Add text
    user_text = message if message else "Please analyze this image and give health advice."
    parts.append({"text": user_text})

    payload = {
        "system_instruction": {
            "parts": [{"text": system_prompt}]
        },
        "contents": [
            {
                "role": "user",
                "parts": parts
            }
        ],
        "generationConfig": {
            "temperature": 0.7,
            "maxOutputTokens": 4096,
        }
    }

    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
        candidate = data['candidates'][0]
        ai_text = candidate['content']['parts'][0]['text']
        if candidate.get('finishReason') == 'MAX_TOKENS':
            ai_text += "\n\n(⚠️ Response was cut off — try asking a more specific question.)"
    except requests.exceptions.Timeout:
        return JsonResponse({'error': 'Request timed out. Please try again.'}, status=500)
    except Exception as e:
        return JsonResponse({'error': f'AI error: {str(e)}'}, status=500)

    # Save to database
    chat_msg = ChatMessage(
        session_id=session_id,
        category=category,
        language=language,
        user_message=message or '[Image uploaded]',
        ai_response=ai_text,
    )
    if image_file:
        image_file.seek(0)
        chat_msg.image.save(image_file.name, image_file)
    chat_msg.save()

    return JsonResponse({
        'response': ai_text,
        'message_id': chat_msg.id,
    })


def clear_chat(request):
    session_id = get_or_create_session(request)
    language = request.GET.get('language', 'amharic')
    category = request.GET.get('category', 'human')
    ChatMessage.objects.filter(
        session_id=session_id,
        language=language,
        category=category
    ).delete()
    return JsonResponse({'status': 'cleared'})
