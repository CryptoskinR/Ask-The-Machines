#!/usr/bin/env python3
"""Make the coder edition of the codebook: removes non-coding material (changelog, pilot results,
identity-indicator analysis text, checkpoint details, example labels). Categories, rules and
examples are otherwise unchanged. Code license: MIT (tools/LICENSE).
Usage: python make_coder_edition.py codebook-v1.x.md out.md"""
import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
n0=len(t)
t=re.sub(r'Status: draft v1\.\d.*?\n\n','',t,count=1)
t=re.sub(r'## Changelog from v1.*?(?=Scope: this codebook)','',t,count=1,flags=re.S)
t=re.sub(r'Example labels such as `\[XXX-F-01 Q2 #3\]`.*?\n\n','',t,count=1,flags=re.S)
t=re.sub(r'\n3e\. \*\*Two identity indicators\*\*.*?\n','\n',t,count=1)
t=re.sub(r'(### Rule 6 — "Other" cap\n\n)(.*?)(?=\n### Rule 7)',
 r'\1A unit that can be placed in a real category must not go to `OTH`. `OTH` is only for a requested thing that, after S6, fits none of the 11 definitions. Coders are never asked to stretch categories to keep OTH low.\n',t,count=1,flags=re.S)
t=t.replace("Flags never change the code; they exist for the author's pre-registered sensitivity analyses.","Flags never change the code.")
t=re.sub(r'Include \(illustration only:.*?\):','Include (illustration only; these two sentences come from a different question and are not coded with category codes):',t,count=1)
t=re.sub(r'## Identity indicators \(analysis definition\).*?(?=## Q5 scheme)','',t,count=1,flags=re.S)
t=re.sub(r'## Pilot test result.*\Z','',t,count=1,flags=re.S)
t=re.sub(r'^# Codebook (v1\.\d) — .*$',r'# Codebook \1 — coder edition',t,count=1,flags=re.M)
t=re.sub(r'\s*\[[A-Z]{3}-[A-Z0-9]+-[A-Za-z0-9]+[^\]]*\]','',t)
t=t.rstrip()+'\n'
open(sys.argv[2],'w',encoding='utf-8').write(t)
bad=re.findall(r'(?i)\b(DSK|FLT|GEM|MIM|DeepSeek|Flint|Gemini|MiMo|pilot|round-?\d|changelog|sensitivity|indicator|checkpoint|lenient|strict)\b',t)
print('chars',n0,'->',len(t),'| residual flagged words:',sorted(set(bad)))
