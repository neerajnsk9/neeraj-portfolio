import re

with open('temp.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Make links absolute
html = html.replace('href="/_next/', 'href="https://sanjayakula-portfolio-lilac.vercel.app/_next/')
html = html.replace('src="/_next/', 'src="https://sanjayakula-portfolio-lilac.vercel.app/_next/')

# Replace specific text based on user prompt details
replacements = {
    "Akula Naga Venkata Sanjay | Cybersecurity Portfolio": "Neeraj Sai Kumar Gunnam | Cloud Computing Portfolio",
    "Portfolio of Akula Naga Venkata Sanjay – Aspiring Cybersecurity Analyst specializing in ethical hacking, encryption, and AI-based security.": "Portfolio of Neeraj Sai Kumar Gunnam - Cloud Computing student and DevOps Enthusiast.",
    "Akula Naga Venkata Sanjay": "Neeraj Sai Kumar Gunnam",
    "Akula Naga Venkata<!-- --> <span class=\"text-emerald-400\">Sanjay</span>": "Neeraj S.K<!-- --> <span class=\"text-emerald-400\">Gunnam</span>",
    "Cybersecurity Analyst": "Cloud & DevOps Enthusiast",
    "margin-left: 0.8rem;": "margin-left: 0.2rem;",
    "Aspiring Cybersecurity Analyst • India": "Aspiring Cloud & DevOps Engineer • India",
    "Cybersecurity, Ethical Hacking, and AI-based security solutions": "Cloud Computing, DevOps, and Automation practices",
    "security tools, encryption systems, and real-world cybersecurity labs like": "AWS, CI/CD pipelines, and infrastructure automation like",
    "https://tryhackme.com/p/sanjayakula60": "#",
    "TryHackMe": "AWS",
    "href=\"/sanjay_resume.pdf\"": "href=\"#\"",
    "Cyber Defense &amp; AI": "Cloud Platforms",
    "100+ TryHackMe": "AWS Certifications",
    "Why Cybersecurity?": "Why Cloud & DevOps?",
    "From encryption systems to network analysis, I&#x27;ve worked with tools like Wireshark, Burp Suite, Nmap and Nikto, and completed over 100 hands-on cybersecurity labs on TryHackMe.": "From virtualizing environments to writing IaC, I've worked heavily with AWS, Docker, Linux, and VMware.",
    "Ethical Hacking": "Continuous Integration",
    "Practicing CTFs, vulnerability scanning, and exploitation in safe lab environments.": "Building continuous deployment pipelines with robust automated testing.",
    "AI &amp; Security": "Infrastructure Code",
    "Exploring how AI models can generate, detect, and defend against modern cyber threats.": "Provisioning full-stack cloud environments using frameworks and orchestration.",
    "security analysis, penetration testing, SOC operations": "Site Reliability, Automation, and Systems Architecture",
    
    # Projects
    "Ghost AI Chatbot": "Trip Planner Website",
    "AI-powered ghost story generator using Google Gemini API with animated, atmospheric UI.": "Travel planning platform with real-time updates helping users schedule journeys seamlessly.",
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
    
    "Encryption–Decryption Tool": "System Administration",
    "Cybersecurity Training Project": "Systems & Web Tools",
    "Web-based encryption tool supporting multiple classic algorithms with real-time results.": "VirtualBox and VMware isolated environments. HTML/Node.js web frameworks.",
    "Algorithms: Caesar, Base64, Binary, Hex, Reverse Text": "Complete setup of virtualized systems",
    "Real-time encryption &amp; decryption": "Node.js application backends",
    "Keyboard shortcuts and strong validation": "Database integrations utilizing MySQL",
    
    # Achievements
    "100+ Cybersecurity Labs": "Oracle Certifications",
    "Completed over 100 hands-on labs": "Certified in Oracle Cloud Infrastructure DevOps Professional and Foundations Associate. Completed FreeCodeCamp Front-End Certification.",
    "practicing web exploitation, privilege escalation, network attacks, and defensive strategies.": "",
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
    
    # Icon background image logic (removing hardcoded headshot so it just looks clean)
    "bg-[url('/assets/sanjay.png')]": "bg-slate-900 border border-emerald-500",
    
    # Small tweaks
    "Sanjayakula003": "neeraj-repo"
}

for old, new in replacements.items():
    html = html.replace(old, new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
