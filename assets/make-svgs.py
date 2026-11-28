# Builds the animated SVGs in assets/. Run: python3 assets/make-svgs.py
from html import escape
F = 'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif"'
M = 'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"'
T = 'font-family="Impact,\'Arial Narrow Bold\',\'Arial Black\',sans-serif"'

# --- hero: googly eyes from the portfolio; pupils wander, eyes blink ---
BLINK = 'keyTimes="0;.9;.93;.96;1" dur="5s" repeatCount="indefinite"'
def eye(cx):
    return f'''<ellipse cx="{cx}" cy="190" rx="118" ry="140" fill="#fff" filter="url(#sh)"><animate attributeName="ry" values="140;140;8;140;140" {BLINK}/></ellipse>
<g class="p"><ellipse cx="{cx}" cy="200" rx="52" ry="62" fill="#0d0f0c"><animate attributeName="ry" values="62;62;4;62;62" {BLINK}/></ellipse></g>'''
title = ''.join(f'<text x="60" y="{y}" font-size="60" font-weight="900" fill="#0d0f0c" {T} letter-spacing="1">{t}</text>'
                for y, t in [(120, 'A PRODUCT MANAGER'), (186, 'WITH AN EYE'), (252, 'FOR DETAIL')])
open('assets/hero-eyes.svg', 'w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="380" viewBox="0 0 1200 380">
<style>.p{{animation:look 6s ease-in-out infinite}}
@keyframes look{{0%,12%{{transform:translate(0,0)}}20%,34%{{transform:translate(-44px,-30px)}}42%,56%{{transform:translate(42px,-24px)}}64%,78%{{transform:translate(30px,40px)}}86%,100%{{transform:translate(0,0)}}}}</style>
<defs><filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#0b5d2c" flood-opacity=".35"/></filter>
<clipPath id="c"><rect width="1200" height="380" rx="28"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="1200" height="380" fill="#2ECC71"/>{title}
<text x="62" y="318" font-size="20" font-weight="600" fill="#0d3b1f" {F}>Hi, I'm Ankit Jha · PM + AI builder · Bengaluru</text>
{eye(800)}{eye(1060)}</g></svg>''')

# --- terminal-style animated cards for projects with no public site ---
def term(slug, title, w, h, acc, lines, dur=9):
    body = ''
    for i, (col, txt) in enumerate(lines):
        t0 = .05 + i * .8 / len(lines)
        body += (f'<text x="26" y="{86 + i * 26}" font-size="14" fill="{col}" {M} opacity="0">{escape(txt)}'
                 f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{t0:.3f};{t0 + .02:.3f};.95;1" dur="{dur}s" repeatCount="indefinite"/></text>')
    open(f'assets/lab-{slug}.svg', 'w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><radialGradient id="r" cx=".85" cy=".1" r=".8"><stop offset="0" stop-color="{acc}" stop-opacity=".35"/><stop offset="1" stop-color="{acc}" stop-opacity="0"/></radialGradient></defs>
<rect width="{w}" height="{h}" rx="16" fill="#0b0d12"/><rect width="{w}" height="{h}" rx="16" fill="url(#r)"/>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="15.5" fill="none" stroke="{acc}" stroke-opacity=".4"/>
<circle cx="26" cy="28" r="6" fill="#ff5f57"/><circle cx="46" cy="28" r="6" fill="#febc2e"/><circle cx="66" cy="28" r="6" fill="#28c840"/>
<text x="{w / 2}" y="33" text-anchor="middle" font-size="13" fill="#8b93a7" {M}>{escape(title)}</text>
{body}<rect x="26" y="{h - 34}" width="10" height="16" fill="{acc}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect></svg>''')

G, C, Y, W, D, P = '#4ade80', '#22d3ee', '#facc15', '#e5e7eb', '#6b7280', '#c084fc'
term('oscar', 'oscar · personal AI system', 480, 700, '#a78bfa', [
    (D, '# telegram → oscar core'), (W, '> send me the rent agreement'), (C, 'router   → life agent'),
    (C, 'life     → devices tool (ssh)'), (Y, 'found 2 PDFs. which one?'), (W, '> the 2026 one'),
    (G, '✓ sent on telegram'), (G, '✓ audit log + board updated'), (D, '# 07:30 cron'), (P, '☀ morning brief ready'), (G, '✓ 3 tasks moved to doing'),
    (D, '# 19:00 evening review'), (W, 'inbox: 14 mails → 2 need you'), (Y, 'draft 2 replies? [y/n]'), (W, '> y'),
    (G, '✓ sent (you approved)'), (D, '5 agents · 1 brain · 1 board'), (G, '✓ oscar is listening')], 12)
term('agentic-office', 'agentic-office · claude code', 480, 560, '#22d3ee', [
    (D, '$ /office ship landing page'), (P, 'chief-of-staff: planning…'), (C, '→ product   : PRD drafted'),
    (C, '→ design    : 3 layouts'), (C, '→ eng       : PR #42 opened'), (C, '→ qa        : 18 tests pass'),
    (Y, '⏸ approval gate: you?'), (W, '> approve'), (C, '→ devops    : deployed'), (C, '→ marketing : launch post'),
    (G, '✓ jira + confluence synced'), (D, '55 agents · 9 departments'), (G, '✓ shipped in one session')], 10)
term('haunted-terminal', 'zsh — haunted', 480, 340, '#a3e635', [
    (W, '~ $ rm -rf node_modules'), (G, '👻 again? third time today.'), (W, '~ $ git push --force'),
    (G, '👻 brave. i like you.'), (W, '~ $ sl'), (G, '👻 did you mean: ls? i did.'), (D, '(gemma, running locally)'),
    (W, '~ $ exit')])
print('ok')
