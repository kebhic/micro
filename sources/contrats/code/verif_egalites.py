# Relecture : verifie les egalites numeriques ecrites dans le texte ($a \times b = c$, fractions, racines).
import re,glob,math
N=r"\d+(?:\{,\}\d+)?"
def num(t):
    t=t.replace("\\,","").replace("\\;","").replace("\\!","").replace("\\displaystyle","").replace("\\big","").replace("\\Big","").replace("\\bigl","").replace("\\bigr","").replace("{,}",".").replace("\\left","").replace("\\right","").strip()
    t=re.sub(r"\\%|\\ ","",t); t=re.sub(r"(\d) (?=\d)",r"\1",t)
    for _ in range(6):
        t=re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}",r"((\1)/(\2))",t); t=re.sub(r"\\frac(\d)(\d)",r"(\1/\2)",t)
        t=re.sub(r"\\frac\{([^{}]*)\}(\d)",r"((\1)/\2)",t); t=re.sub(r"\\frac(\d)\{([^{}]*)\}",r"(\1/(\2))",t)
        t=re.sub(r"\\sqrt\{([^{}]*)\}",r"(R(\1))",t); t=re.sub(r"\\sqrt(\d)",r"(R(\1))",t); t=re.sub(r"\^\{([^{}]*)\}",r"**(\1)",t)
    t=t.replace("\\times","*").replace("\\ln","L").replace("^","**")
    if re.search(r"[a-zA-Z\\{}]",t.replace("R(","(").replace("L(","(")): return None
    t=re.sub(r"(\d|\))\s*\(",r"\1*(",t); t=re.sub(r"\)\s*(\d)",r")*\1",t); t=t.replace("R*(","R(")
    try: return float(eval(t,{"R":math.sqrt,"L":math.log}))
    except Exception: return None
tot=bad=0
for f in sorted(glob.glob("../chapitres/*.qmd")+glob.glob("../annexes/*.qmd")) or sorted(glob.glob("chapitres/*.qmd")+glob.glob("annexes/*.qmd")):
    s=re.sub(r"```.*?```","",open(f).read(),flags=re.S)
    for m in re.finditer(r"\$([^$\n]+)\$",s):
        e=m[1]
        if not re.search(r"=|\\approx",e) or re.search(r"\\le|\\ge|<|>|\\ne|\\iff|\\in\b",e): continue
        P=re.split(r"=|\\approx",e); V=[num(p) for p in P]
        pct="\\%" in e
        for (a,x),(b,y) in zip(zip(P,V),list(zip(P,V))[1:]):
            if x is None or y is None: continue
            tot+=1
            d=re.findall(r"\{,\}(\d+)",b) if re.fullmatch(r"\s*-?"+N.replace(r"\d+(",r"[\d\\, ]+(")+r"\s*(?:\\,)?(?:\\%)?\s*",b) else None
            tol=.5*10**-(len(d[0]) if d else 0)*1.02 if d is not None else .006*max(1,abs(y))
            yy=y/100 if "\\%" in b and "\\%" not in a else y; t=tol/100 if yy!=y else tol
            if abs(x-yy)>t+1e-9: bad+=1; print(f.split("/")[-1][:7],s[:m.start()].count("\n")+1,"|",e,"|",round(x,4),round(yy,4))
print(tot,"egalites lues,",bad,"a regarder")
