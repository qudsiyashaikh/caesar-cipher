import sys
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse
from django.template import Context, Template
from django.urls import path

settings.configure(
    DEBUG=True,
    ROOT_URLCONF=__name__,
    SECRET_KEY="super-secret-key-for-caesar-cipher",
    TEMPLATES=[
        {
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "APP_DIRS": True,
        }
    ],
)

ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def caesar_cipher(text, shift, direction):
    if direction == "decode":
        shift *= -1
    result = []
    for char in text:
        lower_char = char.lower()
        if lower_char in ALPHABET:
            idx = ALPHABET.index(lower_char)
            new_idx = (idx + shift) % len(ALPHABET)
            shifted = ALPHABET[new_idx]
            result.append(shifted.upper() if char.isupper() else shifted)
        else:
            result.append(char)
    return "".join(result)


def cipher_view(request):
    output_text = None
    error = None
    direction = "encode"
    text_val = ""
    shift_val = "3"

    if request.method == "POST":
        direction = request.POST.get("direction", "encode")
        text_val = request.POST.get("text", "")
        shift_val = request.POST.get("shift", "0")

        if direction not in ("encode", "decode"):
            direction = "encode"

        if not text_val.strip():
            error = "Please enter a message to encode or decode."
        else:
            try:
                shift_num = int(shift_val)
                output_text = caesar_cipher(text_val, shift_num, direction)
            except ValueError:
                error = "Please enter a valid whole number for shift."

    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Caesar Cipher - Django</title>
        <style>
            body { font-family: Arial, sans-serif; background: #0f172a; color: #f8fafc; text-align: center; margin-top: 55px; }
            .box { display: inline-block; background: #1e293b; padding: 34px; border-radius: 14px; width: 450px; box-shadow: 0 8px 25px rgba(0,0,0,0.45); border: 1px solid #334155; }
            h2 { color: #38bdf8; margin-top: 0; }
            label { display: block; text-align: left; margin: 12px 0 5px 18px; font-size: 14px; color: #cbd5e1; }
            select, input, textarea { width: 90%; padding: 11px; border-radius: 7px; border: 1px solid #475569; background: #0f172a; color: #fff; font-size: 15px; }
            textarea { height: 75px; resize: vertical; }
            button { width: 95%; padding: 12px; margin-top: 18px; background: #0284c7; color: #fff; border: none; border-radius: 8px; font-size: 16px; font-weight: bold; cursor: pointer; }
            button:hover { background: #0369a1; }
            .result { margin-top: 20px; padding: 15px; background: #064e3b; border: 1px solid #10b981; border-radius: 8px; color: #ecfdf5; word-break: break-word; }
            .cipher-out { font-family: monospace; font-size: 18px; font-weight: bold; color: #6ee7b7; margin-top: 6px; display: block; }
            .error { margin-top: 16px; padding: 12px; background: #7f1d1d; border-radius: 8px; color: #fecaca; font-size: 14px; }
        </style>
    </head>
    <body>
        <div class="box">
            <h2>🔐 Caesar Cipher</h2>
            <form method="POST">
                {% csrf_token %}
                <label>Mode</label>
                <select name="direction">
                    <option value="encode" {% if direction == "encode" %}selected{% endif %}>Encode (Encrypt)</option>
                    <option value="decode" {% if direction == "decode" %}selected{% endif %}>Decode (Decrypt)</option>
                </select>

                <label>Your Message</label>
                <textarea name="text" placeholder="Type your message here..." required>{{ text_val }}</textarea>

                <label>Shift Number</label>
                <input type="number" name="shift" value="{{ shift_val }}" required>

                <button type="submit">Run Cipher</button>
            </form>

            {% if error %}
                <div class="error">{{ error }}</div>
            {% endif %}

            {% if output_text is not None %}
                <div class="result">
                    <div>Result ({{ direction|title }}):</div>
                    <span class="cipher-out">{{ output_text }}</span>
                </div>
            {% endif %}
        </div>
    </body>
    </html>
    """
    t = Template(html_content)
    c = Context({
        "output_text": output_text,
        "error": error,
        "direction": direction,
        "text_val": text_val,
        "shift_val": shift_val,
        "request": request,
    })
    return HttpResponse(t.render(c))


urlpatterns = [
    path("", cipher_view),
]

if __name__ == "__main__":
    execute_from_command_line([sys.argv[0], "runserver"])