import math
import main

ESPN_URL = "https://site.api.espn.com/apis/site/v2/sports/soccer/fifa.world/scoreboard"
websource = "site.api.espn.com"

def poisson(k, lam):
    return (lam ** k) * math.exp(-lam) / math.factorial(k)

def norm(code):
    return main.aliases.get(code.strip().upper(), code.strip().upper())