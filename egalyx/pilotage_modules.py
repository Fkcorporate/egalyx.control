"""
egalyx/pilotage_modules.py — le rapport au comité et le tableau de bord stratégique ne montrent que les modules attribués
à l'organisation par le super admin.

Une partie dont le module n'est pas attribué disparaît : section du rapport (et sa numérotation, son réglage), phrase de la
synthèse, décision attendue, carte ou bloc du tableau de bord. Un module « standard » reste ouvert tant que le super admin
n'a pas fait de choix explicite pour l'organisation (modules_client.module_ouvert) : rien ne change pour les organisations
dont les modules n'ont jamais été réglés.
"""
CODES = ('cartographie', 'kri', 'incidents', 'plans_action', 'audit', 'recommandations', 'tiers', 'alertes',
         'formation_conformite', 'controle_budgetaire')

# sections du rapport au comité → modules dont au moins un doit être attribué
SECTIONS_COMITE = {
    'profil': ('cartographie',), 'top_risques': ('cartographie',), 'appetence': ('cartographie',),
    'plans': ('plans_action',), 'incidents': ('incidents',), 'kri': ('kri',),
    'audit': ('audit', 'recommandations'), 'conformite': ('tiers', 'alertes', 'formation_conformite'),
}


class Ouverts(dict):
    """{code module: bool} ; un code inconnu est considéré comme ouvert. Lisible dans un gabarit : mo.kri, mo['kri']."""

    def __missing__(self, cle):
        return True

    def __getattr__(self, cle):
        if cle.startswith('_'):
            raise AttributeError(cle)
        return self[cle]


TOUT_OUVERT = Ouverts()


def ouverts(cid):
    """Modules ouverts pour l'organisation. Sans organisation (gabarit de démonstration, super admin sans client) : tout."""
    if not cid:
        return TOUT_OUVERT
    try:
        from models import db, Client
        if db.session.get(Client, cid) is None:
            return TOUT_OUVERT
        from egalyx.modules_client import module_ouvert
        return Ouverts({c: bool(module_ouvert(cid, c)) for c in CODES})
    except Exception:  # noqa: BLE001  — en cas de doute, ne rien masquer (comportement d'avant)
        return TOUT_OUVERT


def un_ouvert(mo, codes):
    return any(mo[c] for c in codes)


def sections_comite_fermees(cid):
    mo = ouverts(cid)
    return {s for s, codes in SECTIONS_COMITE.items() if not un_ouvert(mo, codes)}


def pour_gabarit():
    """Pour les gabarits : modules ouverts de l'organisation courante."""
    try:
        from egalyx.commun import client_id_courant
        return ouverts(client_id_courant())
    except Exception:  # noqa: BLE001
        return TOUT_OUVERT


def enregistrer(app):
    app.jinja_env.globals['pilotage_modules'] = pour_gabarit
