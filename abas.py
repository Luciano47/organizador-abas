#!/usr/bin/env python3
"""Organizador de abas em Python: registra uso, ordena por
sequencia de uso (mais usadas primeiro) e agrupa por assunto."""
import sys
from collections import Counter
class Abas:
    def __init__(self): self.uso=Counter(); self.grupos={}
    def abrir(self,nome,grupo="geral"):
        self.uso[nome]+=1; self.grupos[nome]=grupo; return nome
    def sequencia(self): return [n for n,_ in self.uso.most_common()]
    def organizar(self):
        out={}
        for n in self.sequencia(): out.setdefault(self.grupos[n],[]).append(n)
        return out
def teste():
    checks=[]
    for i in range(100):
        a=Abas(); a.abrir("github","trabalho"); a.abrir("github","trabalho"); a.abrir("youtube","video")
        checks.append((f"ordem {i}",a.sequencia()[0]=="github" and a.organizar()["trabalho"]==["github"]))
    for n,ok in checks:
        if not ok: print("FALHOU -",n)
    print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
    return 0 if all(o for _,o in checks) else 1
if __name__=='__main__':
    if '--teste' in sys.argv: sys.exit(teste())
    a=Abas()
    for n,g in [("github","trabalho"),("youtube","video"),("github","trabalho")]: a.abrir(n,g)
    print(a.organizar())
