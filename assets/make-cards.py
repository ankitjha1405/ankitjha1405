# Generates assets/card-*.svg project cards. Run: python3 assets/make-cards.py
from html import escape
P = [
 ("hustlkr","Hustlkr","AI operating system for adult life","Money plans, goal roadmaps, calculators, mentorship","LIVE · hustlkr.in",["Next.js","Supabase","Claude API"],"#FF6B00","#3a1600"),
 ("pmforces","PMForces","PM interviews, Codeforces-style","Practice cases, get graded, climb the rating ladder","LIVE · pmforces.vercel.app",["Next.js","TypeScript","Claude API"],"#7C5CFF","#160f3d"),
 ("agentic-office","Agentic Office","A 55-agent software company","Chief of Staff, 9 departments, approval gates","OPEN SOURCE",["Claude Code","Python","Jira"],"#22D3EE","#04252d"),
 ("product-quest","Product Quest","Practice-first PM learning","Hands-on quests for early-career product managers","LIVE · product-quest",["Next.js","TypeScript"],"#34D399","#04291c"),
 ("bolkhata","BolKhata","Voice-first Hindi khata","Speak a sale in Hinglish, the ledger writes itself","HACKATHON",["React","FastAPI","SQLite"],"#FACC15","#2e2600"),
 ("gitavatar","GitAvatar","Your avatar, as ASCII art","Turn any GitHub avatar into README-ready ASCII","LIVE · gitavatar",["JavaScript","Canvas"],"#F472B6","#33071f"),
 ("haunted-terminal","Haunted Terminal","A local Gemma ghost in zsh","An on-device LLM that haunts your shell","OPEN SOURCE",["Gemma","zsh","Ollama"],"#A3E635","#1a2a03"),
 ("loan24","Loan24 Onboarding","Lending onboarding that proves itself","Identity, docs, signature, premises checks + human handover","PROTOTYPE",["Mobile-first","JS"],"#60A5FA","#071c3a"),
]
F="font-family=\"-apple-system,Segoe UI,Helvetica,Arial,sans-serif\""
for slug,name,tag,sub,badge,stack,acc,bg in P:
    chips,x="",28
    for s in stack:
        w=len(s)*7.6+22
        chips+=f'<rect x="{x}" y="196" width="{w:.0f}" height="26" rx="13" fill="none" stroke="{acc}" stroke-opacity=".55"/><text x="{x+w/2:.0f}" y="213" text-anchor="middle" font-size="12" fill="#e5e7eb" {F}>{escape(s)}</text>'
        x+=w+8
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="250" viewBox="0 0 480 250">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg}"/><stop offset="1" stop-color="#0b0b10"/></linearGradient>
<radialGradient id="r" cx=".9" cy=".1" r=".7"><stop offset="0" stop-color="{acc}" stop-opacity=".45"/><stop offset="1" stop-color="{acc}" stop-opacity="0"/></radialGradient></defs>
<rect width="480" height="250" rx="18" fill="url(#g)"/><rect width="480" height="250" rx="18" fill="url(#r)"/>
<rect x=".5" y=".5" width="479" height="249" rx="17.5" fill="none" stroke="{acc}" stroke-opacity=".35"/>
<circle cx="34" cy="38" r="5" fill="{acc}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>
<text x="48" y="43" font-size="12" letter-spacing="1.5" fill="{acc}" font-weight="700" {F}>{escape(badge)}</text>
<text x="28" y="100" font-size="34" font-weight="800" fill="#fff" {F}>{escape(name)}</text>
<text x="28" y="132" font-size="16" fill="#f3f4f6" {F}>{escape(tag)}</text>
<text x="28" y="160" font-size="13" fill="#9ca3af" {F}>{escape(sub)}</text>
{chips}</svg>'''
    open(f"assets/card-{slug}.svg","w").write(svg)
print("ok",len(P))
