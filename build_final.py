import re

html = open('temp.html', 'r', encoding='utf-8').read()

# 1. Strip React scripts & opacity
html = re.sub(r'<script.*?</script>', '', html, flags=re.DOTALL)
html = re.sub(r'style="opacity:\s*0;\s*transform:[^"]+"', '', html)

# 2. Fix CSS Links
html = html.replace('href="/_next/static/css/', 'href="https://sanjayakula-portfolio-lilac.vercel.app/_next/static/css/')
html = html.replace('src="/_next/static/media/', 'src="https://sanjayakula-portfolio-lilac.vercel.app/_next/static/media/')

# -- Hero --
html = html.replace("Akula Naga Venkata Sanjay", "Neeraj Sai Kumar Gunnam")
html = html.replace("Akula Naga Venkata<!-- --> <span class=\"text-emerald-400\">Sanjay</span>", "Neeraj Sai Kumar<!-- --> <span class=\"text-emerald-400\">Gunnam</span>")
html = html.replace("Cybersecurity Analyst</p>", "Cloud & DevOps Engineer</p>")
html = html.replace("Aspiring Cybersecurity Analyst • India", "Aspiring Cloud & DevOps Engineer • India")
html = html.replace("Cybersecurity Portfolio", "Cloud & DevOps Portfolio")

html = html.replace("A passionate Computer Science student focused on<!-- --> <span class=\"text-emerald-300\">Cybersecurity, Ethical Hacking, and AI-based security solutions</span>. Experienced with security tools, encryption systems, and real-world cybersecurity labs like<!-- --> <a href=\"https://tryhackme.com/p/sanjayakula60\" target=\"_blank\" rel=\"noopener noreferrer\" class=\"text-emerald-300 hover:underline\">TryHackMe</a>", "A passionate Computer Science student focused on <span class=\"text-emerald-300\">DevOps and Cloud Computing</span>. Experienced with continuous integration, deployment pipelines, cloud platforms, and tools like <span class=\"text-emerald-300\">AWS</span>")

html = html.replace("Active Threat Hunter", "Cloud & DevOps Enthusiast")
html = html.replace("Exploring networks, cryptography and ethical hacking every day.", "Implementing continuous integration and automated deployments every day.")

html = html.replace("Cyber Defense &amp; AI", "Cloud Computing")
html = html.replace("100+ TryHackMe", "DevOps Pipelines")

# -- About --
html = html.replace("Why Cybersecurity?", "About Me")
about_text = """<p class="text-sm text-slate-300 md:text-[15px]">I am a Cloud Computing student with a strong interest in DevOps and modern cloud technologies. I enjoy building secure, scalable, and efficient systems using tools like AWS and automation practices.</p>
<p class="text-sm text-slate-300 md:text-[15px]">With a foundation in programming and web development, I aim to bridge development and operations by implementing continuous integration, deployment pipelines, and cloud-based solutions. I am passionate about learning new technologies and solving real-world problems through innovation.</p>"""
html = re.sub(r'<p class="text-sm text-slate-300 md:text-\[15px\]">I am a Computer Science student specializing in.*?</p>\s*<p class="text-sm text-slate-300 md:text-\[15px\]">From encryption systems.*?</p>', about_text, html, flags=re.DOTALL)

html = html.replace("Ethical Hacking</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Practicing CTFs, vulnerability scanning, and exploitation in safe lab environments.", "DevOps & CI/CD</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Building pipelines, provisioning infrastructure as code, and managing automated deployments.")
html = html.replace("AI &amp; Security</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Exploring how AI models can generate, detect, and defend against modern cyber threats.", "Cloud Platforms</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Designing highly available architectures and integrating serverless cloud solutions.")
html = html.replace("security analysis, penetration testing, SOC operations", "Cloud Administration, DevOps practices, site reliability engineering")

# -- Skills section replacement exactly! --
skills_content = """
<div class="grid gap-5 md:grid-cols-2">
    <!-- Card 1 -->
    <div class="glass-card relative overflow-hidden rounded-2xl border border-emerald-500/20 p-4">
        <div class="pointer-events-none absolute inset-0 bg-gradient-to-br from-emerald-500/30 to-emerald-500/5 opacity-30"></div>
        <div class="relative space-y-3">
            <div class="flex items-center justify-between">
                <div class="flex items-center gap-2">
                    <h3 class="text-sm font-semibold text-emerald-300">Languages</h3>
                </div>
            </div>
            <div class="space-y-2.5">
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>C++</span><span class="text-emerald-300">85%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:85%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>Java</span><span class="text-emerald-300">80%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:80%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>C</span><span class="text-emerald-300">75%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:75%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>Python</span><span class="text-emerald-300">80%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:80%"></div></div></div>
            </div>
        </div>
    </div>
    
    <!-- Card 2 -->
    <div class="glass-card relative overflow-hidden rounded-2xl border border-emerald-500/20 p-4">
        <div class="pointer-events-none absolute inset-0 bg-gradient-to-br from-sky-500/40 to-emerald-500/5 opacity-30"></div>
        <div class="relative space-y-3">
            <div class="flex items-center justify-between">
                <div class="flex items-center gap-2">
                    <h3 class="text-sm font-semibold text-emerald-300">Web & Databases</h3>
                </div>
            </div>
            <div class="space-y-2.5">
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>HTML & CSS</span><span class="text-emerald-300">90%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:90%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>Node.js</span><span class="text-emerald-300">75%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:75%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>MySQL</span><span class="text-emerald-300">80%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:80%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>MongoDB</span><span class="text-emerald-300">75%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:75%"></div></div></div>
            </div>
        </div>
    </div>
    
    <!-- Card 3 -->
    <div class="glass-card relative overflow-hidden rounded-2xl border border-emerald-500/20 p-4">
        <div class="pointer-events-none absolute inset-0 bg-gradient-to-br from-purple-500/40 to-emerald-500/5 opacity-30"></div>
        <div class="relative space-y-3">
            <div class="flex items-center justify-between">
                <div class="flex items-center gap-2">
                    <h3 class="text-sm font-semibold text-emerald-300">Cloud & DevOps Tools</h3>
                </div>
            </div>
            <div class="space-y-2.5">
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>AWS</span><span class="text-emerald-300">85%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:85%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>DevOps Tools</span><span class="text-emerald-300">80%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:80%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>VirtualBox</span><span class="text-emerald-300">85%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:85%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>VMware</span><span class="text-emerald-300">80%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:80%"></div></div></div>
            </div>
        </div>
    </div>
    
    <!-- Card 4 -->
    <div class="glass-card relative overflow-hidden rounded-2xl border border-emerald-500/20 p-4">
        <div class="pointer-events-none absolute inset-0 bg-gradient-to-br from-amber-500/40 to-emerald-500/5 opacity-30"></div>
        <div class="relative space-y-3">
            <div class="flex items-center justify-between">
                <div class="flex items-center gap-2">
                    <h3 class="text-sm font-semibold text-emerald-300">Soft Skills</h3>
                </div>
            </div>
            <div class="space-y-2.5">
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>Problem-Solving</span><span class="text-emerald-300">90%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:90%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>Teamwork</span><span class="text-emerald-300">85%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:85%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>Time Management</span><span class="text-emerald-300">80%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:80%"></div></div></div>
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>Adaptability</span><span class="text-emerald-300">90%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:90%"></div></div></div>
            </div>
        </div>
    </div>
</div>
"""
html = re.sub(r'(<section id="skills".*?<h2 class="section-title">Technical Arsenal</h2>.*?)<div class="grid gap-5 md:grid-cols-2">.*?</section>', r'\g<1>' + skills_content + '</section>', html, flags=re.DOTALL)


# -- Projects Section --
html = html.replace("Security Projects", "Development Projects")
# Project 1
html = html.replace("Ghost AI Chatbot", "Secure AUTH Web Page")
html = html.replace("AI-powered ghost story generator using Google Gemini API with animated, atmospheric UI.", "Secure authentication system using SHA-256 hashing.")
html = html.replace("Real-time NLP analysis &amp; interactive storytelling", "Python backend validation")
html = html.replace("Animated fog, particles and floating lights", "MongoDB persistence")
html = html.replace("Folklore knowledge library", "HTML & CSS interfaces")
# Project 2
html = html.replace("Secure Password Manager", "Trip Planner Website")
html = html.replace("Desktop password manager with encrypted credential storage and secure master password.", "Travel planning platform with real-time updates.")
html = html.replace("AES-128 encryption using Fernet", "Real-time PHP operations")
html = html.replace("SHA-256 based key derivation", "MySQL scheduling")
html = html.replace("SQLite secure database with Tkinter GUI", "Tailwind styling")


# -- Certifications Section --
html = html.replace("Security Foundations", "Cloud Certifications")
# Cert 1
html = html.replace("Cyber Security and Ethical Hacking", "OCI DevOps Professional")
html = html.replace("Techvanto Academy", "Oracle Cloud Infrastructure")
html = html.replace("Hands-on ethical hacking, vulnerability assessment, and security fundamentals.", "Comprehensive understanding of Oracle DevOps processes.")
# Cert 2
html = html.replace("Packet Switching Networks and Algorithms", "Oracle OCI Foundation Associate")
html = html.replace("Core networking algorithms and packet switching concepts.", "Fundamental core networking setup and cloud algorithms.")
# Cert 3
html = html.replace("The Bits and Bytes of Computer Networking", "Coursera Networking Certifications")
html = html.replace("Network layers, protocols, and infrastructure basics.", "Network protocols, subnetting, and infrastructure basics.")


# -- Achievements Section --
# Top 10 Hackathon
html = html.replace("100+ Cybersecurity Labs", "Top 10 in Hackathon")
html = html.replace("Completed over 100 hands-on labs on<!-- --> <a href=\"https://tryhackme.com/p/sanjayakula60\" target=\"_blank\" rel=\"noopener noreferrer\" class=\"text-emerald-300 hover:underline\">TryHackMe</a>, practicing web exploitation, privilege escalation, network attacks, and defensive strategies.", "Ranked Top 10 in Hackathon (150+ participants) showcasing advanced problem-solving logic.")
# FreeCodeCamp Front-End
html = html.replace("Top 3 – Hack-Ethics Hackathon", "FreeCodeCamp Front-End")
html = html.replace("Ranked in the top 3 in the Hack-Ethics Hackathon organized by SPIRIT at Lovely Professional University, showcasing strong problem-solving and ethical hacking skills.", "Earned FreeCodeCamp Front-End Certification validating mastery in HTML, CSS, JavaScript, and UI algorithms.")


# -- Education Section --
html = html.replace("Bachelor of Technology – Computer Science and Engineering", "B.Tech CSE")
html = html.replace("CGPA: 7.15", "CGPA: 7.37")
html = html.replace("Sasi Junior College", "Intermediate")
html = html.replace("Score: 92.6%", "89%")
html = html.replace("Roots School", "Matriculation")
html = html.replace("Score: 99.5%", "99.3%")

# Images and Contact
html = html.replace("sanjayakula60@gmail.com", "neerajchowdary1@gmail.com")
html = html.replace("+919381656135", "+917075202599")
html = html.replace("+91-9381656135", "+91-7075202599")
html = html.replace("Sanjayakula003", "neerajchowdary1")

# The original temp.html doesn't actually have a photo string to replace! It's just a generic empty box!
# We MUST surgically inject the image div directly into the hero box.
target_box = '<div class="relative h-64 w-64 overflow-hidden rounded-3xl border border-emerald-400/60 bg-slate-900/80 md:h-80 md:w-80">'
injection = target_box + '<div class="absolute inset-0 bg-cover bg-center" style="background-image: url(\'profile.jpg\');"></div>'
html = html.replace(target_box, injection)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
