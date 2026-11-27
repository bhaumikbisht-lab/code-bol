"""Demo mode: high-quality canned answers for the example problems.

Used when no GEMINI_API_KEY is configured, so the app starts and
fully works with ZERO secrets. Keyword matching is intentionally
simple and forgiving (Hinglish + English keywords).
"""

EXAMPLES = [
    {
        "id": "sum",
        "label": "Do numbers ka sum",
        "problem": "Do numbers ka sum nikalo",
        "keywords": ["sum", "jod", "add", "plus", "do number", "two number"],
        "code": (
            'a = int(input("Pehla number daalo: "))\n'
            'b = int(input("Dusra number daalo: "))\n'
            "total = a + b\n"
            'print("Sum =", total)'
        ),
        "explanation": [
            "input() se user se pehla number maanga, aur int() se use number me badla.",
            "Waise hi dusra number liya.",
            "Dono numbers ko jod kar total me rakh diya.",
            "print() se answer screen par dikhaya.",
        ],
    },
    {
        "id": "max",
        "label": "List me sabse bada number",
        "problem": "List me sabse bada number dhoondo",
        "keywords": ["bada", "max", "largest", "greatest", "sabse bada"],
        "code": (
            "numbers = [12, 45, 7, 89, 23]\n"
            "sabse_bada = numbers[0]\n"
            "for n in numbers:\n"
            "    if n > sabse_bada:\n"
            "        sabse_bada = n\n"
            'print("Sabse bada number:", sabse_bada)'
        ),
        "explanation": [
            "Ek list banayi jisme 5 numbers hain.",
            "Maan liya pehla number hi sabse bada hai.",
            "List ke har number ko ek-ek karke check karenge.",
            "Agar naya number ab tak ke sabse bade se bada hai, to wahi naya sabse bada ban jayega.",
            "Loop khatam hone ke baad jo bacha, wahi sabse bada number hai.",
            "print() se answer dikhaya.",
        ],
    },
    {
        "id": "factorial",
        "label": "Factorial nikalo",
        "problem": "Kisi number ka factorial nikalo",
        "keywords": ["factorial", "fact"],
        "code": (
            'n = int(input("Number daalo: "))\n'
            "fact = 1\n"
            "for i in range(1, n + 1):\n"
            "    fact = fact * i\n"
            'print("Factorial =", fact)'
        ),
        "explanation": [
            "User se number liya aur int() se use number me badla.",
            "fact ko 1 se shuru kiya, kyunki guna karne me 1 se shuru karte hain.",
            "1 se lekar n tak har number pe loop chalega.",
            "Har baar fact ko us number se guna karke naya fact banaya.",
            "Aakhir me factorial print kar diya.",
        ],
    },
]

GENERIC_CODE = (
    "# Code Bol — Demo mode\n"
    'print("Demo mode me sirf example problems chalte hain.")\n'
    'print("Neeche diye gaye examples me se ek try karo,")\n'
    'print("ya apni Gemini API key lagakar koi bhi problem poochho.")'
)

GENERIC_EXPLANATION = [
    "Ye line batati hai ki app abhi demo mode me chal raha hai.",
    "Demo mode me Gemini key nahi hoti, isliye ready-made jawab milte hain.",
    "Neeche wale example buttons me se ek dabakar dekho — wahan poora code aur explanation milega.",
    "Live mode chahiye to backend me GEMINI_API_KEY set karo, phir koi bhi problem poochh sakte ho.",
]


def solve_demo(problem: str) -> dict:
    """Return a canned answer. Always returns valid code + explanation."""
    text = problem.lower()
    for example in EXAMPLES:
        if any(kw in text for kw in example["keywords"]):
            return {
                "code": example["code"],
                "explanation": [
                    {"line": i + 1, "text": t}
                    for i, t in enumerate(example["explanation"])
                ],
            }
    return {
        "code": GENERIC_CODE,
        "explanation": [
            {"line": i + 1, "text": t} for i, t in enumerate(GENERIC_EXPLANATION)
        ],
    }
