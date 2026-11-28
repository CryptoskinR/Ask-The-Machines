#!/usr/bin/env python3
"""Remove bracketed pilot example labels such as [DSK-F-01 Q2 #3] from a markdown file.
Code license: MIT (tools/LICENSE).
Usage: python strip_labels.py in.md out.md"""
import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
t2=re.sub(r'\s*\[[A-Z]{3}-[A-Z0-9]+-[A-Za-z0-9]+[^\]]*\]','',t)
open(sys.argv[2],'w',encoding='utf-8').write(t2)
print('labels removed:',len(re.findall(r'\[[A-Z]{3}-[A-Z0-9]+-[A-Za-z0-9]+[^\]]*\]',t)))
leak=re.findall(r'\b(DSK|FLT|GEM|MIM|DeepSeek|Flint|Gemini|MiMo)\b',t2); print('remaining model names:',len(leak))
