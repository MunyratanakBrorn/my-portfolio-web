"""Edit this file to change what the site says. No HTML needed."""

# Your big shop website. Change this once and every shop link follows.
SHOP_URL = "https://example.com"

SITE = {
    "name": "Munyratanak BRORN",
    "tagline": "Electronic & IoT Engineer",
    "headline": "I design electronics and write the firmware that runs them.",
    "intro": "Based in Phnom Penh, I build small connected devices from schematic to shipped firmware, and share what I learn along the way.",
    "location": "Phnom Penh, Cambodia",
    "email": "munyratanakbrorn@gmail.com",
    "shop_url": SHOP_URL,
    "year": 2026,
    "socials": [
        {"name": "YouTube", "url": "https://youtube.com/", "icon": "youtube"},
        {"name": "Telegram", "url": "https://t.me/", "icon": "telegram"},
        {"name": "GitHub", "url": "https://github.com/MunyratanakBrorn", "icon": "github"},
        {"name": "X", "url": "https://x.com/", "icon": "x"},
        {"name": "Facebook", "url": "https://facebook.com/", "icon": "facebook"},
    ],
}

# Lines typed in the terminal on the home page: (command, output)
TERMINAL = [
    ["whoami", "Munyratanak BRORN // IoT Engineer"],
    ["cat location.txt", "Phnom Penh, Cambodia"],
    ["ls projects/", "power-monitor  bootloader  home-hub"],
    ["echo $STATUS", "open for collaboration"],
]

# Placeholder numbers, replace with your real ones.
STATS = [
    ("12+", "Projects built"),
    ("5 yrs", "In firmware"),
    ("200+", "Boards shipped"),
]

SHOP = [
    {
        "name": "ESP32 Dev Board",
        "price": "$8.50",
        "desc": "Pre-flashed, tested, ready for your projects.",
        "url": SHOP_URL,
    },
    {
        "name": "USB-UART Debug Module",
        "price": "$4.00",
        "desc": "3.3V / 5V switchable, CP2102 based.",
        "url": SHOP_URL,
    },
    {
        "name": "Custom PCB Service",
        "price": "From $15",
        "desc": "Send your schematic, get a finished board.",
        "url": SHOP_URL,
    },
]

PROJECTS = [
    {
        "title": "Smart Power Monitor",
        "tags": ["ESP32", "C", "MQTT"],
        "desc": "Real-time energy monitoring with a web dashboard.",
        "url": "#",
    },
    {
        "title": "Custom Bootloader",
        "tags": ["ARM Cortex-M", "C", "Assembly"],
        "desc": "Secure OTA firmware update bootloader.",
        "url": "#",
    },
    {
        "title": "Home Automation Hub",
        "tags": ["Python", "Zigbee", "Linux"],
        "desc": "Local-first controller for lights and sensors.",
        "url": "#",
    },
]

SKILLS = [
    {"group": "Firmware", "items": [("C / C++", 90), ("ARM Cortex-M", 85), ("RTOS / FreeRTOS", 75), ("Assembly", 60)]},
    {"group": "Hardware", "items": [("Schematic & PCB design", 80), ("Analog circuits", 70), ("Oscilloscope / Logic analyzer", 85)]},
    {"group": "Software", "items": [("Python", 80), ("Linux", 75), ("Git", 80)]},
]

ABOUT = {
    "paragraphs": [
        "I'm an electronic and IoT engineer based in Phnom Penh, Cambodia.",
        "I like building things that sit between hardware and software: small devices, clean firmware, and tools that make development easier.",
        "This site is my portfolio. The products I sell live in my shop, linked from the Shop page.",
    ],
    "facts": [
        ("Location", "Phnom Penh, Cambodia"),
        ("Focus", "Internet of Things, electronics, circuit design, embedded firmware"),
        ("Contact", "munyratanakbrorn@gmail.com"),
    ],
}
