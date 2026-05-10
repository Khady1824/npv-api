from decimal import Decimal, getcontext

# Définition de la précision (important en finance)
getcontext().prec = 28


def validate_inputs(rate, cashflows):
    """
    Valide les entrées du calcul

    :param rate: taux d'actualisation
    :param cashflows: liste de flux
    """

    rate = Decimal(rate)

    if rate < -1:
        raise ValueError("Taux invalide (doit être > -100%)")

    if not cashflows:
        raise ValueError("La liste des flux est vide")

    for cf in cashflows:
        try:
            Decimal(cf)
        except:
            raise ValueError(f"Flux invalide : {cf}")


def npv(rate, cashflows):
    """
    Calcule la Valeur Actuelle Nette (VAN)

    :param rate: taux d'actualisation
    :param cashflows: liste de flux
    :return: Decimal
    """

    rate = Decimal(rate)
    total = Decimal("0")

    for t, cf in enumerate(cashflows):
        cf = Decimal(cf)

        # Actualisation du flux
        discounted = cf / ((Decimal("1") + rate) ** t)

        total += discounted

    return total


def npv_alt(rate, cashflows):
    """
    Version alternative du calcul de la VAN (pour vérification)
    """

    rate = Decimal(rate)

    return sum(
        Decimal(cf) / ((Decimal("1") + rate) ** t)
        for t, cf in enumerate(cashflows)
    )


def verify_npv(rate, cashflows):
    """
    Vérifie la cohérence du calcul en comparant deux méthodes
    """

    validate_inputs(rate, cashflows)

    result_main = npv(rate, cashflows)
    result_alt = npv_alt(rate, cashflows)

    # Tolérance d'erreur très faible
    tolerance = Decimal("0.000001")

    if abs(result_main - result_alt) > tolerance:
        raise ValueError("Incohérence détectée dans le calcul")

    return result_main


def npv_explained(rate, cashflows):
    """
    Calcule la VAN avec détail des étapes (audit)
    """

    rate = Decimal(rate)
    details = []
    total = Decimal("0")

    for t, cf in enumerate(cashflows):
        cf = Decimal(cf)

        discounted = cf / ((Decimal("1") + rate) ** t)

        details.append({
            "periode": t,
            "flux": cf,
            "actualise": discounted
        })

        total += discounted

    return total, details
