"""Edit this file to change what the site says. No HTML needed."""

# Your big shop website. Change this once and every shop link follows.
SHOP_URL = "https://t.me/raatanakk"
#HOME_URL = "https://t.me/raatanakk"

SITE = {
    "name": "Munyratanak BRORN",
    "tagline": "Electronic and IoT Engineer",
    "headline": "Transforming ideas and real-world problems into practical, innovative solutions.",
    "intro": "From Kampot ased in Phnom Penh. I hold a Bachelor of Technology in Electronics Engineering and bring over 4 years of hands-on experience in electronics, IoT, and hardware development. I'm passionate about building solutions that connect the physical and digital worlds, from circuit design and firmware to communication protocols, backend integration, and user-facing applications.",
    "location": "Phnom Penh, Cambodia",
    "email": "munyratanakbrorn@gmail.com",
    "shop_url": SHOP_URL,
    "year": 2026,
    "socials": [
        {"name": "YouTube", "url": "www.youtube.com/@munyratanakbr", "icon": "youtube"},
        {"name": "Telegram", "url": "https://t.me/raatanakk", "icon": "telegram"},
        {"name": "GitHub", "url": "https://github.com/MunyratanakBrorn", "icon": "github"},
        {"name": "X", "url": "https://x.com/munyraatanakk", "icon": "x"},
        {"name": "Facebook", "url": "https://facebook.com/", "icon": "facebook"},
    ],
}

# Lines typed in the terminal on the home page: (command, output)
TERMINAL = [
    ["whoami", "Munyratanak BRORN // Electronic & IoT Engineer"],
    ["cat location.txt", "Phnom Penh, Cambodia"],
    ["ls projects/", "smart-electrical-energy-management-system water-quality-detection-system water-level-monitoring-system iBus-communication-remote control FPV drone-FC/ESC/telemetry"],
    ["echo $STATUS", "open for freelance and discussion"],
]

# Placeholder numbers, replace with your real ones.
STATS = [
    ("100+", "Projects built"),
    ("4+ yrs", "In electronics & IoT"),
    ("10+", "Solutions delivered"),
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
    {"group": "Firmware/Framework", "items": [("C / C++", 90), ("STM32CubeIDE", 85), ("PlatformIO/Arduino", 90), ("ESP-IDF/microPython", 75)]},
    {"group": "Hardware", "items": [("Schematic & PCB design", 80), ("Analog circuits", 70), ("Oscilloscope / Logic analyzer", 85)]},
    {"group": "Software", "items": [("Python", 80), ("Linux", 75), ("Git", 80)]},
]

ABOUT = {
    "paragraphs": [
        "An Electronics and IoT Engineer with 4+ years of hands-on experience in digital hardware design for robotics, drones, and IoT using Arduino, ESP32, STM32 and SiLabs MCUs.",
        "I specialize in MCU-based system development (AVR, ARM, 8051 architectures) and I have strong experience in industrial communication including MODBUS RTU , TCP/IP,  Ethernet, Wi-Fi, GSM and LoRa.",
        "I am also skilled in Embedded C, C++, micro-pythonand Python, with solid experience in firmware development, and IoT infrastructure/system architectur design.",
    ],
    "facts": [
        ("Location", "Phnom Penh, Cambodia"),
        ("Focus", "IoT, electronics, hardware design"),
        ("Contact", "munyratanakbrorn@gmail.com"),
    ],
}
