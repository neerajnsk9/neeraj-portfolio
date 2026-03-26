import re
import os

with open('temp.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Strip all <script> tags to kill Next.js hydration (preventing React from overwriting our changes)
html = re.sub(r'<script.*?</script>', '', html, flags=re.DOTALL)

# 2. Fix opacity and transforms so elements are visible without Framer Motion
html = re.sub(r'style="opacity:\s*0;\s*transform:[^"]+"', '', html)
html = html.replace('opacity:0', 'opacity:1') # just in case

# 3. Inject CSS for absolute paths
html = html.replace('href="/_next/static/css/', 'href="https://sanjayakula-portfolio-lilac.vercel.app/_next/static/css/')

# 4. Hero Section Replacement
html = re.sub(
    r'<h1 class="text-balance text-4xl font-semibold tracking-tight neon-text md:text-5xl lg:text-6xl">.*?</h1>',
    '<h1 class="text-balance text-4xl font-semibold tracking-tight neon-text md:text-5xl lg:text-6xl">Neeraj Sai Kumar <span class="text-emerald-400">Gunnam</span></h1>',
    html, flags=re.DOTALL
)

html = re.sub(
    r'<p class="text-sm font-medium uppercase tracking-\[0\.2em\] text-emerald-300">.*?</p>',
    '<p class="text-sm font-medium uppercase tracking-[0.2em] text-emerald-300">Cloud Computing Student | DevOps Enthusiast</p>',
    html, flags=re.DOTALL
)

html = re.sub(
    r'<p class="max-w-xl text-sm text-slate-300 md:text-\[15px\]">.*?</p>',
    '<p class="max-w-xl text-sm text-slate-300 md:text-[15px]">A passionate Computer Science student focused on <span class="text-emerald-300">Cloud Computing, DevOps, and Automation Architecture</span>. Experienced with continuous integration, scalable AWS architectures, and robust deployment pipelines.</p>',
    html, flags=re.DOTALL
)

# Fix top-left logo text
html = html.replace("Akula Naga Venkata Sanjay", "Neeraj Sai Kumar Gunnam")
html = html.replace("Cybersecurity Analyst", "Cloud & DevOps Engineer")
html = html.replace("Cybersecurity Portfolio", "DevOps Portfolio")
html = html.replace("Cyber Defense &amp; AI", "Cloud Architecture")
html = html.replace("100+ TryHackMe", "AWS Projects")

# 5. About Section
html = html.replace("Why Cybersecurity?", "About Me")
about_text = """<p class="text-sm text-slate-300 md:text-[15px]">I am a Cloud Computing student with a strong interest in DevOps and modern cloud technologies. I enjoy building secure, scalable, and efficient systems using tools like AWS and automation practices.</p>
<p class="text-sm text-slate-300 md:text-[15px]">With a foundation in programming and web development, I aim to bridge development and operations by implementing continuous integration, deployment pipelines, and cloud-based solutions. I am passionate about learning new technologies and solving real-world problems through innovation.</p>"""
html = re.sub(
    r'<p class="text-sm text-slate-300 md:text-\[15px\]">I am a Computer Science student specializing in.*?</p>\s*<p class="text-sm text-slate-300 md:text-\[15px\]">From encryption systems.*?</p>',
    about_text, html, flags=re.DOTALL
)

html = html.replace("Ethical Hacking</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Practicing CTFs, vulnerability scanning, and exploitation in safe lab environments.", "DevOps & CI/CD</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Building pipelines, provisioning infrastructure as code, and managing containerized applications.")
html = html.replace("AI &amp; Security</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Exploring how AI models can generate, detect, and defend against modern cyber threats.", "Cloud Platforms</p></div><p class=\"mt-2 text-[13px] text-slate-300\">Designing highly available architectures, serverless integrations, and cost-optimized cloud solutions.")
html = html.replace("security analysis, penetration testing, SOC operations", "Site Reliability Engineering, DevOps practices, Cloud Administration")

# 6. Skills Section
# Here we just aggressively rewrite the 4 skill cards using targeted replacement to ensure perfect precision.
# We will find the specific <h3> blocks and replace their whole container content.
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
                <div class="space-y-1"><div class="flex items-center justify-between text-[12px] text-slate-300"><span>VirtualBox & VMware</span><span class="text-emerald-300">85%</span></div><div class="h-1.5 overflow-hidden rounded-full bg-slate-800/80"><div class="h-1.5 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-300 shadow-cyber-glow" style="width:85%"></div></div></div>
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
# Replace the old grid of 4 cards with our exact requested skills
html = re.sub(r'<div class="grid gap-5 md:grid-cols-2">.*?</div>\s*</section>', skills_content + '</section>', html, flags=re.DOTALL)


# 7. Projects Section
html = html.replace("Security Projects", "Development & Architectures")
html = html.replace("Ghost AI Chatbot", "Trip Planner Website")
html = html.replace("AI-powered ghost story generator using Google Gemini API with animated, atmospheric UI.", "Travel planning platform with real-time updates and scheduling.")
html = html.replace("Real-time NLP analysis &amp; interactive storytelling", "Real-time updates")
html = html.replace("Animated fog, particles and floating lights", "APIs integration")
html = html.replace("Folklore knowledge library", "Dynamic rendering")

html = html.replace("Desktop Security", "Web Authentication")
html = html.replace("Secure Password Manager", "Secure AUTH Web Page")
html = html.replace("Desktop password manager with encrypted credential storage and secure master password.", "Secure authentication system using SHA-256 hashing for data protection.")
html = html.replace("AES-128 encryption using Fernet", "SHA-256 hashing algorithms")
html = html.replace("SQLite secure database with Tkinter GUI", "MongoDB data persistence with HTML/CSS frontend")


# 8. Certifications Section
html = html.replace("Security Foundations", "Cloud Certifications")
html = html.replace("Cyber Security and Ethical Hacking", "OCI DevOps Professional")
html = html.replace("Techvanto Academy", "Oracle")
html = html.replace("Hands-on ethical hacking, vulnerability assessment, and security fundamentals.", "Oracle Cloud Infrastructure DevOps engineering and automation.")
html = html.replace("June 2025 \u2013 July 2025", "Certified")

html = html.replace("Packet Switching Networks and Algorithms", "OCI Foundation Associate")
html = html.replace("Core networking algorithms and packet switching concepts.", "Foundations of Oracle Cloud Infrastructure services.")

html = html.replace("The Bits and Bytes of Computer Networking", "Networking Certifications")
html = html.replace("Network layers, protocols, and infrastructure basics.", "Advanced networking concepts.")


# 9. Achievements Section
html = html.replace("100+ Cybersecurity Labs", "FreeCodeCamp Certified")
html = html.replace("Completed over 100 hands-on labs on<!-- --> <a href=\"https://tryhackme.com/p/sanjayakula60\" target=\"_blank\" rel=\"noopener noreferrer\" class=\"text-emerald-300 hover:underline\">TryHackMe</a>, practicing web exploitation, privilege escalation, network attacks, and defensive strategies.", "Successfully earned the Front-End Development certification validating HTML, CSS, and modern framework skills.")


# 10. Education Section
html = html.replace("Bachelor of Technology \u2013 Computer Science and Engineering", "B.Tech CSE")
html = html.replace("CGPA: 7.15", "CGPA: 7.37")
html = html.replace("Sasi Junior College", "Intermediate Board")
html = html.replace("Score: 92.6%", "Score: 89%")
html = html.replace("Roots School", "Matriculation Board")
html = html.replace("Score: 99.5%", "Score: 99.3%")

# Images and Contact
html = html.replace("/assets/sanjay.png", "profile.jpg")
html = html.replace("sanjayakula60@gmail.com", "neerajchowdary1@gmail.com")
html = html.replace("+919381656135", "+917075202599")
html = html.replace("+91-9381656135", "+91-7075202599")
html = html.replace("Sanjayakula003", "neerajchowdary1")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
