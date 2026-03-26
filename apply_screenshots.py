import re

html = open('temp.html', 'r', encoding='utf-8').read()

# 1. Strip React scripts & opacity
html = re.sub(r'<script.*?</script>', '', html, flags=re.DOTALL)
html = re.sub(r'style="opacity:\s*0;\s*transform:[^"]+"', '', html)

# 2. Fix CSS Links
html = html.replace('href="/_next/static/css/', 'href="https://sanjayakula-portfolio-lilac.vercel.app/_next/static/css/')
html = html.replace('src="/_next/static/media/', 'src="https://sanjayakula-portfolio-lilac.vercel.app/_next/static/media/')

# Replacements based literally on the screenshots:
replacements = {
    # Navbar / Header
    "Cybersecurity Portfolio": "Cloud & DevOps Portfolio",
    "Akula Naga Venkata Sanjay": "Neeraj Sai Kumar Gunnam",
    "Akula Naga Venkata<!-- --> <span class=\"text-emerald-400\">Sanjay</span>": "Neeraj Sai Kumar<!-- --> <span class=\"text-emerald-400\">Gunnam</span>",
    "Cybersecurity Analyst</p>": "Cloud & DevOps Engineer</p>",
    "Aspiring Cybersecurity Analyst • India": "ASPIRING CLOUD & DEVOPS ENGINEER • INDIA",

    # Hero Details
    "Cyber Defense &amp; AI</p>": "Cloud Automation</p>",
    "A passionate Computer Science student focused on<!-- --> <span class=\"text-emerald-300\">Cybersecurity, Ethical Hacking, and AI-based security solutions</span>. Experienced with security tools, encryption systems, and real-world cybersecurity labs like<!-- --> <a href=\"https://tryhackme.com/p/sanjayakula60\" target=\"_blank\" rel=\"noopener noreferrer\" class=\"text-emerald-300 hover:underline\">TryHackMe</a>": "A passionate Computer Science student focused on <span class=\"text-emerald-300\">Cloud Infrastructure, DevOps, and Automation Architecture</span>. Experienced with security tools, encryption systems, and real-world cybersecurity labs like <span class=\"text-emerald-300\">Hands-on Labs</span>",
    "Active Threat Hunter": "Cloud Architect",
    "Exploring networks, cryptography and ethical hacking every day.": "Exploring scalable deployments, CI/CD, and automation every day.",
    "100+ TryHackMe": "100+ Hands-on Labs",

    # About Settings
    "Why Cybersecurity?": "Why Cloud & DevOps?",
    "Cybersecurity, Ethical Hacking, and AI-driven security applications": "Cloud Technologies, CI/CD, and Automation Strategy",
    "I enjoy breaking systems ethically, understanding how attacks work, and then building stronger defenses.": "I enjoy architecting highly scalable systems and deploying resilient backend infrastructure, and then building stronger defenses.",
    "Wireshark, Burp Suite, Nmap and Nikto": "AWS, Docker, Kubernetes, and Jenkins",
    "TryHackMe": "Hands-on Labs",
    "Ethical Hacking</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Practicing CTFs, vulnerability scanning, and exploitation in safe lab environments.": "DEVOPS & CI/CD</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Building pipelines, provisioning infrastructure as code, and managing microservices.",
    "AI &amp; Security</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Exploring how AI models can generate, detect, and defend against modern cyber threats.": "CLOUD STRATEGY</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Designing highly available setups, container orchestration, and serverless applications.",
    "security analysis, penetration testing, SOC operations": "Cloud Administration, DevOps practices, site reliability engineering",

    # Skills - Programming Languages
    # It shows 7 skills string: Java, C, C++, Python, HTML, CSS, JavaScript in Screenshot. The original has these exactly!

    # Skills - Frameworks & Libraries
    "Tkinter": "Terraform",
    "Hashlib": "Linux",
    "Cryptography": "Bash Scripting",
    "SQLite3": "Git/GitHub",

    # Skills - Cloud Tools (Security Tools & Networks)
    "Security Tools &amp; Networks": "Cloud Tools",
    "Wireshark": "AWS",
    "Burp Suite": "Docker",
    "Nmap": "Kubernetes",
    "Nikto": "Jenkins",

    # Skills - CS & Soft Skills
    "DBMS / SQL": "Database Management",

    # Image
    "/assets/sanjay.png": "profile.jpg",
    "bg-[url('/assets/sanjay.png')]": "bg-[url('profile.jpg')]",

    # Contact details
    "sanjayakula60@gmail.com": "neerajchowdary1@gmail.com",
    "+91-9381656135": "+91-7075202599",
    "+919381656135": "+917075202599",
    "Sanjayakula003": "neerajchowdary1"
}

for old, new in replacements.items():
    html = html.replace(old, new)


# The Achievements section in the user's screenshot was actually perfectly identical to temp.html, so I will NOT modify it!

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
