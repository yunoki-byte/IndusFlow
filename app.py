
def calcul_trs(temps_planifie, temps_arret, cadence_ideale,
               quantite_totale, quantite_conforme):
    temps_fonctionnement = temps_planifie - temps_arret

    disponibilite = temps_fonctionnement / temps_planifie
    performance = quantite_totale / (
        temps_fonctionnement * cadence_ideale
    )
    qualite = quantite_conforme / quantite_totale

    trs = disponibilite * performance * qualite

    return disponibilite, performance, qualite, trs


def analyse_pareto(arrets):
    total = sum(arrets.values())
    cumul = 0

    print("\n--- Analyse des arrêts ---")

    for cause, duree in sorted(
        arrets.items(), key=lambda x: x[1], reverse=True
    ):
        pourcentage = duree / total * 100
        cumul += pourcentage

        print(
            f"{cause}: {duree} min | "
            f"{pourcentage:.1f}% | Cumul: {cumul:.1f}%"
        )


# Données fictives de démonstration
arrets = {
    "Changement de lot": 45,
    "Blocage convoyeur": 20,
    "Défaut capteur": 15,
    "Manque de produit": 10
}

d, p, q, trs = calcul_trs(
    480, sum(arrets.values()), 35, 12000, 11800
)

print("=== IndusFlow ===")
print(f"Disponibilité : {d:.2%}")
print(f"Performance : {p:.2%}")
print(f"Qualité : {q:.2%}")
print(f"TRS : {trs:.2%}")

analyse_pareto(arrets)
