import os
import re
import urllib.request

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req).read().decode('utf-8')

html = open('temp.html', 'r', encoding='utf-8').read()

replacements = {
    "Akula Naga Venkata Sanjay | Cybersecurity Portfolio": "Neeraj Sai Kumar Gunnam | Cloud Computing Portfolio",
    "Portfolio of Akula Naga Venkata Sanjay \u2013 Aspiring Cybersecurity Analyst specializing in ethical hacking, encryption, and AI-based security.": "Portfolio of Neeraj Sai Kumar Gunnam - Cloud Computing student and DevOps Enthusiast.",
    "Portfolio of Akula Naga Venkata Sanjay": "Portfolio of Neeraj Sai Kumar Gunnam",
    "Akula Naga Venkata Sanjay": "Neeraj Sai Kumar Gunnam",
    "Akula Naga Venkata": "Neeraj S.K",
    "Sanjay": "Gunnam",
    "Cybersecurity Analyst": "Cloud & DevOps Enthusiast",
    "Aspiring Cybersecurity Analyst • India": "Aspiring Cloud & DevOps Engineer • India",
    "Cybersecurity, Ethical Hacking, and AI-based security solutions": "Cloud Computing, DevOps, and Automation practices",
    "security tools, encryption systems, and real-world cybersecurity labs like": "AWS, CI/CD pipelines, and infrastructure automation like",
    "https://tryhackme.com/p/sanjayakula60": "#",
    "TryHackMe": "AWS",
    "href=\"/sanjay_resume.pdf\"": "href=\"#\"",
    "Cyber Defense & AI": "Cloud Platforms",
    "Cyber Defense &amp; AI": "Cloud Platforms",
    "100+ TryHackMe": "AWS Certifications",
    "Why Cybersecurity?": "Why Cloud & DevOps?",
    "From encryption systems to network analysis, I&#x27;ve worked with tools like Wireshark, Burp Suite, Nmap and Nikto, and completed over 100 hands-on cybersecurity labs on TryHackMe.": "From virtualizing environments to writing IaC, I've worked heavily with AWS, Docker, Linux, and VMware.",
    "From encryption systems to network analysis, I've worked with tools like Wireshark, Burp Suite, Nmap and Nikto, and completed over 100 hands-on cybersecurity labs on TryHackMe.": "From virtualizing environments to writing IaC, I've worked heavily with AWS, Docker, Linux, and VMware.",
    "Ethical Hacking": "Continuous Integration",
    "Practicing CTFs, vulnerability scanning, and exploitation in safe lab environments.": "Building continuous deployment pipelines with robust automated testing.",
    "AI & Security": "Infrastructure Code",
    "AI &amp; Security": "Infrastructure Code",
    "Exploring how AI models can generate, detect, and defend against modern cyber threats.": "Provisioning full-stack cloud environments using orchestration.",
    "security analysis, penetration testing, SOC operations": "Site Reliability, Automation, and Systems Architecture",
    
    # Projects
    "Ghost AI Chatbot": "Trip Planner Website",
    "AI-powered ghost story generator using Google Gemini API with animated, atmospheric UI.": "Travel planning platform with real-time updates helping users schedule journeys seamlessly.",
    "Real-time NLP analysis & interactive storytelling": "Real-time updates and scheduling",
    "Real-time NLP analysis &amp; interactive storytelling": "Real-time updates and scheduling",
    "Animated fog, particles and floating lights": "Comprehensive MySQL database backend",
    "Folklore knowledge library": "Interactive user dashboard with robust PHP backend",
    "Google Gemini API": "PHP",
    
    "Secure Password Manager": "Secure AUTH Web Page",
    "Desktop password manager with encrypted credential storage and secure master password.": "Secure authentication system using SHA-256 cryptographic hashing to ensure data integrity.",
    "AES-128 encryption using Fernet": "SHA-256 for data integrity",
    "SHA-256 based key derivation": "Robust backend validation",
    "SQLite secure database with Tkinter GUI": "MongoDB data persistence",
    "Tkinter": "MongoDB",
    
    "Encryption\u2013Decryption Tool": "System Administration",
    "Encryption–Decryption Tool": "System Administration",
    "Cybersecurity Training Project": "Systems & Web Tools",
    "Web-based encryption tool supporting multiple classic algorithms with real-time results.": "VirtualBox and VMware isolated environments. HTML/Node.js web frameworks.",
    "Algorithms: Caesar, Base64, Binary, Hex, Reverse Text": "Complete setup of virtualized systems",
    "Real-time encryption & decryption": "Node.js application backends",
    "Real-time encryption &amp; decryption": "Node.js application backends",
    "Keyboard shortcuts and strong validation": "Database integrations utilizing MySQL",
    
    # Achievements
    "100+ Cybersecurity Labs": "Oracle Certifications",
    "Completed over 100 hands-on labs": "Certified in Oracle Cloud Infrastructure DevOps Professional",
    "practicing web exploitation, privilege escalation, network attacks, and defensive strategies.": "and Foundations Associate. Completed FreeCodeCamp Front-End Certification.",
    "Top 3 \u2013 Hack-Ethics Hackathon": "Top 10 \u2013 Hackathon",
    "Top 3 – Hack-Ethics Hackathon": "Top 10 – Hackathon",
    "Ranked in the top 3": "Ranked in the top 10 among 150+ participants",
    "Hack-Ethics Hackathon": "Campus Hackathon",
    
    # Timeline
    "Sasi Junior College": "Board of Intermediate Education",
    "Score: 92.6%": "Score: 89%",
    "Roots School": "Secondary Board Education",
    "Score: 99.5%": "Score: 99.3%",
    "CGPA: 7.15": "CGPA: 7.37",
    
    # Contact
    "sanjayakula60@gmail.com": "neerajchowdary1@gmail.com",
    "+91-9381656135": "+91-7075202599",
    "+919381656135": "+917075202599",
    "© <!-- -->2026<!-- --> Akula Naga Venkata Sanjay": "© <!-- -->2026<!-- --> Neeraj Sai Kumar Gunnam",
    "© 2026 Akula Naga Venkata Sanjay": "© 2026 Neeraj Sai Kumar Gunnam",
    
    "Sanjayakula003": "neerajchowdary1",
    
    # Fix the image URL so it uses the local profile.jpg or whatever local file the user drops!
    "/assets/sanjay.png": "profile.jpg",
    "bg-[url('profile.jpg')]": "bg-[url('/profile.jpg')]" # Tailwind classes fix
}

# 1. Update HTML
for old, new in replacements.items():
    html = html.replace(old, new)

# Set absolute mapping for specific static directories we won't clone, to avoid 404
html = html.replace('href="/_next/static/css/', 'href="https://sanjayakula-portfolio-lilac.vercel.app/_next/static/css/')

# 2. Download and patch ALL JS chunks
scripts = re.findall(r'src="(/_next/.*?\.js)"', open('temp.html', 'r', encoding='utf-8').read())
for script in scripts:
    url = 'https://sanjayakula-portfolio-lilac.vercel.app' + script
    local_path = '.' + script
    os.makedirs(os.path.dirname(local_path), exist_ok=True)
    try:
        content = fetch(url)
        for old, new in replacements.items():
            content = content.replace(old, new)
        with open(local_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Patched {script}")
    except Exception as e:
        print(f"Failed {script}: {e}")

# The html now has modified text, and local references.
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("SUCCESS")
