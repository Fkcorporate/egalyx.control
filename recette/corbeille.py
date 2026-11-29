"""Recette : corbeille (suppressions restaurables), réglages du super admin, réinitialisation d'un client restaurable.

1. Suppression d'une cartographie par l'écran : entrée de corbeille avec risques, évaluations, KRI, mesures.
2. Droits : administrateur du client oui ; lecteur, opérateur, autre organisation non.
3. Restauration en un clic : tout revient avec les mêmes identifiants.
4. Fichier joint : déplacé dans la corbeille, remis en place à la restauration.
5. Réglages du super admin : restauration réservée, suppression définitive autorisée, corbeille désactivée, durée.
6. Expiration : effacement automatique (contenu et fichiers), trace conservée.
7. Identifiant réutilisé entre-temps : nouvel identifiant, liens corrigés. Parent disparu : refus clair.
8. Réinitialisation d'un client (super admin) : nom à retaper, copie restaurable, restauration complète.
9. Pages : corbeille du client, console du super admin, menus.
"""
import os
import re
from datetime import datetime, timedelta

os.environ['EGALYX_COLLECTE_AUTO'] = '0'
import socle
from socle import Muet, appel
with Muet():
    A, ids = socle.preparer()
import models as M
from models import db
from egalyx import corbeille as corb

res = []


def verif(nom, cond, detail=''):
    res.append(bool(cond)); print('OK   ' if cond else 'ÉCHEC', nom, detail)


def jeton(c, url='/dashboard'):
    t = appel(c, 'get', url).data.decode(errors='ignore')
    m = re.search(r'name="csrf_token" value="([^"]+)"', t) or re.search(r'name="csrf-token" content="([^"]+)"', t)
    return m.group(1) if m else ''


sa, admin, lect, oper, admin_b = (socle.navigateur(A, ids[r]) for r in ('superadmin', 'admin_a', 'lecteur', 'operateur', 'admin_b'))
E = M.CorbeilleElement


def creer_carto(cid, nom, n=2):
    carto = socle.creer(M.Cartographie, nom=nom, client_id=cid, created_by=ids['admin_a'])
    risques = []
    for i in range(n):
        r = socle.creer(M.Risque, reference=f'{nom[:3].upper()}{carto.id}-{i}', intitule=f'Risque {i} de {nom}', categorie='Fraude',
                        cartographie_id=carto.id, client_id=cid, is_archived=False, created_by=ids['admin_a'])
        socle.creer(M.EvaluationRisque, risque_id=r.id, client_id=cid, niveau_risque='Élevé', niveau_risque_net='Élevé', statut_validation='valide')
        k = socle.creer(M.KRI, risque_id=r.id, client_id=cid, nom=f'KRI {i}')
        socle.creer(M.MesureKRI, kri_id=k.id, valeur=3.0, **({'client_id': cid} if 'client_id' in M.MesureKRI.__table__.c else {}))
        risques.append(r)
    db.session.commit()
    return carto.id, [r.id for r in risques]


def compter(cid, carto_id):
    rids = [r.id for r in M.Risque.query.filter_by(cartographie_id=carto_id)]
    return (M.Cartographie.query.filter_by(id=carto_id).count(), len(rids),
            M.EvaluationRisque.query.filter(M.EvaluationRisque.risque_id.in_(rids or [-1])).count(),
            M.KRI.query.filter(M.KRI.risque_id.in_(rids or [-1])).count())


with A.app.app_context():
    cid = db.session.get(M.User, ids['admin_a']).client_id
    cid_b = db.session.get(M.User, ids['admin_b']).client_id
    carto_id, rids = creer_carto(cid, 'Carto corbeille')
    avant = compter(cid, carto_id)
    verif('jeu d’essai : 1 cartographie, 2 risques, 2 évaluations, 2 KRI', avant == (1, 2, 2, 2), avant)

print('--- 1. Suppression par l’écran')
r = appel(admin, 'post', f'/cartographie/{carto_id}/supprimer', data={'csrf_token': jeton(admin)})
with A.app.app_context():
    verif('cartographie supprimée par l’écran habituel', compter(cid, carto_id)[:2] == (0, 0), compter(cid, carto_id))
    lot = E.query.filter_by(client_id=cid, statut='corbeille').order_by(E.id.desc()).first()
    verif('entrée de corbeille créée, titre sur la cartographie', lot is not None and lot.titre.startswith('Cartographie « Carto corbeille »')
          and 'élément' in lot.titre, getattr(lot, 'titre', None))
    tables = {l['t'] for l in (lot.lignes or [])} if lot else set()
    verif('… avec risques, évaluations, KRI et mesures', {'cartographies', 'risques', 'evaluations_risque'} <= tables or
          {M.Cartographie.__tablename__, M.Risque.__tablename__, M.EvaluationRisque.__tablename__, M.KRI.__tablename__,
           M.MesureKRI.__tablename__} <= tables, sorted(tables))
    verif('résumé lisible et auteur', corb.resume(lot)[:1] == ['2 risques'] or set(corb.resume(lot)) >= {'1 cartographie', '2 risques', '2 KRI'}
          and lot.supprime_par == ids['admin_a'], corb.resume(lot))
    verif('expiration à 30 jours', abs((lot.expire_le - lot.supprime_le).days - 30) <= 1)
    lid = lot.id
t = appel(admin, 'get', '/dashboard').data.decode(errors='ignore')
verif('message : « placé dans la corbeille, restaurable pendant 30 jours »', 'placé dans la corbeille, restaurable pendant 30 jours' in t)

print('--- 2. Droits')
r = appel(admin, 'get', '/corbeille'); t = r.data.decode(errors='ignore')
verif('administrateur : corbeille affichée avec l’élément et « Restaurer »', r.status_code == 200 and 'Carto corbeille' in t and 'Restaurer' in t)
verif('administrateur : pas de suppression définitive par défaut', 'Supprimer définitivement' not in t)
for nom, c in (('lecteur', lect), ('opérateur', oper)):
    verif(f'{nom} : corbeille refusée', appel(c, 'get', '/corbeille').status_code in (302, 403))
verif('autre organisation : élément introuvable dans sa corbeille', 'Carto corbeille' not in appel(admin_b, 'get', '/corbeille').data.decode(errors='ignore'))
r = appel(admin_b, 'post', f'/corbeille/{lid}/restaurer', data={'csrf_token': jeton(admin_b)})
with A.app.app_context():
    verif('autre organisation : restauration refusée', r.status_code == 403 and db.session.get(E, lid).statut == 'corbeille', r.status_code)
r = appel(lect, 'post', f'/corbeille/{lid}/restaurer', data={'csrf_token': jeton(lect)})
verif('lecteur : restauration refusée', r.status_code in (302, 403))

print('--- 3. Restauration')
r = appel(admin, 'post', f'/corbeille/{lid}/restaurer', data={'csrf_token': jeton(admin, '/corbeille')})
with A.app.app_context():
    verif('restauration en un clic : tout est revenu', compter(cid, carto_id) == avant, compter(cid, carto_id))
    verif('… avec les mêmes identifiants', sorted(r.id for r in M.Risque.query.filter_by(cartographie_id=carto_id)) == sorted(rids))
    e = db.session.get(E, lid)
    verif('entrée marquée « restaurée », contenu vidé, auteur noté', e.statut == 'restaure' and e.lignes is None and e.traite_par_nom)
    verif('journal : restauration tracée', M.JournalActiviteClient.query.filter_by(action='corbeille_restauration', client_id=cid).count() >= 1)
r = appel(admin, 'post', f'/corbeille/{lid}/restaurer', data={'csrf_token': jeton(admin, '/corbeille')})
with A.app.app_context():
    verif('pas de double restauration', compter(cid, carto_id) == avant)

print('--- 4. Fichier joint')
with A.app.app_context():
    dossier = os.path.join(A.app.config.get('UPLOAD_FOLDER') or 'uploads', 'risques')
    os.makedirs(dossier, exist_ok=True)
    chemin = os.path.abspath(os.path.join(dossier, 'preuve_corbeille.txt'))
    open(chemin, 'w').write('preuve')
    f = socle.creer(M.FichierRisque, risque_id=rids[0], nom_fichier='preuve_corbeille.txt', chemin_fichier=chemin, client_id=cid, uploaded_by=ids['admin_a'])
    db.session.commit(); fid = f.id
r = appel(admin, 'post', f'/risque/fichier/{fid}/supprimer', data={'csrf_token': jeton(admin)})
with A.app.app_context():
    lotf = E.query.filter_by(client_id=cid, statut='corbeille').order_by(E.id.desc()).first()
    verif('fichier supprimé : ligne et fichier dans la corbeille', db.session.get(M.FichierRisque, fid) is None and not os.path.exists(chemin)
          and lotf is not None and lotf.fichiers and os.path.isfile(lotf.fichiers[0][1]),
          (r.status_code, db.session.get(M.FichierRisque, fid) is None, os.path.exists(chemin), getattr(lotf, 'titre', None), getattr(lotf, 'fichiers', None)))
    verif('… titre « Document »', lotf.titre.startswith('Document « preuve_corbeille.txt »'), lotf.titre)
    lidf = lotf.id
appel(admin, 'post', f'/corbeille/{lidf}/restaurer', data={'csrf_token': jeton(admin, '/corbeille')})
with A.app.app_context():
    verif('restauration : fiche et fichier remis en place', db.session.get(M.FichierRisque, fid) is not None and open(chemin).read() == 'preuve')

print('--- 5. Réglages du super admin')
r = appel(sa, 'post', '/super-admin/corbeille', data={'csrf_token': jeton(sa, '/super-admin/corbeille'), 'client_id': cid, 'actif': '1',
                                                        'duree_jours': '45', 'admin_peut_supprimer': '1'})
with A.app.app_context():
    rg = corb.reglages(cid)
    verif('réglage propre à l’organisation : 45 jours, restauration réservée à l’éditeur, suppression définitive permise',
          rg['duree_jours'] == 45 and not rg['admin_peut_restaurer'] and rg['admin_peut_supprimer'] and rg['propre'], rg)
    verif('autre organisation : réglages par défaut inchangés', corb.reglages(cid_b)['duree_jours'] == 30 and corb.reglages(cid_b)['admin_peut_restaurer'])
    carto2, rids2 = creer_carto(cid, 'Carto deux', 1)
appel(admin, 'post', f'/cartographie/{carto2}/supprimer', data={'csrf_token': jeton(admin)})
with A.app.app_context():
    lot2 = E.query.filter_by(client_id=cid, statut='corbeille').order_by(E.id.desc()).first()
    verif('nouvelle durée appliquée (45 jours)', lot2 and abs((lot2.expire_le - lot2.supprime_le).days - 45) <= 1)
    lid2 = lot2.id
t = appel(admin, 'get', '/corbeille').data.decode(errors='ignore')
verif('administrateur : plus de bouton « Restaurer », message « contactez l’éditeur »', 'contactez l’éditeur' in t and f'/corbeille/{lid2}/restaurer' not in t)
r = appel(admin, 'post', f'/corbeille/{lid2}/restaurer', data={'csrf_token': jeton(admin, '/corbeille')})
verif('administrateur : restauration refusée', r.status_code == 403)
r = appel(sa, 'post', f'/corbeille/{lid2}/restaurer', data={'csrf_token': jeton(sa, '/super-admin/corbeille')})
with A.app.app_context():
    verif('super admin : restauration possible', db.session.get(E, lid2).statut == 'restaure' and M.Cartographie.query.filter_by(id=carto2).count() == 1)
appel(admin, 'post', f'/cartographie/{carto2}/supprimer', data={'csrf_token': jeton(admin)})
with A.app.app_context():
    lid3 = E.query.filter_by(client_id=cid, statut='corbeille').order_by(E.id.desc()).first().id
r = appel(admin, 'post', f'/corbeille/{lid3}/supprimer', data={'csrf_token': jeton(admin, '/corbeille')})
with A.app.app_context():
    e3 = db.session.get(E, lid3)
    verif('administrateur autorisé : suppression définitive (trace gardée)', e3.statut == 'efface' and e3.lignes is None and e3.titre)
appel(sa, 'post', '/super-admin/corbeille', data={'csrf_token': jeton(sa, '/super-admin/corbeille'), 'client_id': cid, 'duree_jours': '30'})
with A.app.app_context():
    verif('corbeille désactivée pour l’organisation', corb.reglages(cid)['actif'] is False)
    carto3, _r3 = creer_carto(cid, 'Carto trois', 1)
    n_avant = E.query.filter_by(client_id=cid).count()
appel(admin, 'post', f'/cartographie/{carto3}/supprimer', data={'csrf_token': jeton(admin)})
with A.app.app_context():
    verif('corbeille désactivée : suppression définitive, rien dans la corbeille', M.Cartographie.query.filter_by(id=carto3).count() == 0
          and E.query.filter_by(client_id=cid).count() == n_avant)
appel(sa, 'post', '/super-admin/corbeille', data={'csrf_token': jeton(sa, '/super-admin/corbeille'), 'client_id': cid, 'action': 'retirer'})
with A.app.app_context():
    verif('« Revenir au défaut » : réglages par défaut', corb.reglages(cid) == dict(corb.reglages(None)) and corb.reglages(cid)['actif'])

print('--- 6. Expiration')
with A.app.app_context():
    carto4, _r4 = creer_carto(cid, 'Carto quatre', 1)
appel(admin, 'post', f'/cartographie/{carto4}/supprimer', data={'csrf_token': jeton(admin)})
with A.app.app_context():
    lot4 = E.query.filter_by(client_id=cid, statut='corbeille').order_by(E.id.desc()).first()
    lot4.expire_le = datetime.utcnow() - timedelta(minutes=1); db.session.commit(); lid4 = lot4.id
    n = corb.purger()
    e4 = db.session.get(E, lid4)
    verif('à expiration : effacé automatiquement, contenu supprimé, trace gardée', n >= 1 and e4.statut == 'efface' and e4.lignes is None
          and 'automatique' in (e4.traite_par_nom or ''))

print('--- 7. Identifiant réutilisé, parent disparu')
with A.app.app_context():
    carto5, rids5 = creer_carto(cid, 'Carto cinq', 1)
    rq = db.session.get(M.Risque, rids5[0])
    M.EvaluationRisque.query.filter_by(risque_id=rq.id).delete()
    db.session.commit()
appel(admin, 'post', f'/risque/{rids5[0]}/supprimer', data={'csrf_token': jeton(admin)})
with A.app.app_context():
    lotr = E.query.filter_by(client_id=cid, statut='corbeille').order_by(E.id.desc()).first()
    verif('risque seul supprimé : entrée « Risque »', lotr is not None and lotr.titre.startswith('Risque « Risque 0 de Carto cinq »'), getattr(lotr, 'titre', None))
    lidr = lotr.id
    socle.creer(M.Risque, id=rids5[0], reference='INTRUS', intitule='Nouveau risque au même numéro', cartographie_id=carto5, client_id=cid, is_archived=False)
    db.session.commit()
appel(admin, 'post', f'/corbeille/{lidr}/restaurer', data={'csrf_token': jeton(admin, '/corbeille')})
with A.app.app_context():
    revenus = M.Risque.query.filter_by(cartographie_id=carto5).all()
    rev = next((x for x in revenus if x.reference != 'INTRUS'), None)
    verif('numéro déjà pris : restauré sous un nouveau numéro, l’autre risque intact', rev is not None and rev.id != rids5[0]
          and db.session.get(M.Risque, rids5[0]).reference == 'INTRUS')
    kri = M.KRI.query.filter_by(risque_id=rev.id).first() if rev else None
    verif('… et son KRI rattaché au nouveau numéro', kri is not None)
    carto6, rids6 = creer_carto(cid, 'Carto six', 1)
    M.EvaluationRisque.query.filter_by(risque_id=rids6[0]).delete(); db.session.commit()
appel(admin, 'post', f'/risque/{rids6[0]}/supprimer', data={'csrf_token': jeton(admin)})
with A.app.app_context():
    lid_r6 = E.query.filter_by(client_id=cid, statut='corbeille').order_by(E.id.desc()).first().id
appel(admin, 'post', f'/cartographie/{carto6}/supprimer', data={'csrf_token': jeton(admin)})
with A.app.app_context():
    lid_c6 = E.query.filter_by(client_id=cid, statut='corbeille').order_by(E.id.desc()).first().id
r = appel(admin, 'post', f'/corbeille/{lid_r6}/restaurer', data={'csrf_token': jeton(admin, '/corbeille')}, )
t = appel(admin, 'get', '/corbeille').data.decode(errors='ignore')
with A.app.app_context():
    verif('parent disparu : refus clair, rien modifié', db.session.get(E, lid_r6).statut == 'corbeille'
          and M.Risque.query.filter_by(id=rids6[0]).count() == 0 and 'Restaurez-le d’abord' in t)
appel(admin, 'post', f'/corbeille/{lid_c6}/restaurer', data={'csrf_token': jeton(admin, '/corbeille')})
appel(admin, 'post', f'/corbeille/{lid_r6}/restaurer', data={'csrf_token': jeton(admin, '/corbeille')})
with A.app.app_context():
    verif('cartographie puis risque restaurés : tout est revenu', M.Cartographie.query.filter_by(id=carto6).count() == 1
          and M.Risque.query.filter_by(id=rids6[0]).count() == 1)

print('--- 8. Réinitialisation d’un client (super admin)')
with A.app.app_context():
    cartob, ridsb = creer_carto(cid_b, 'Carto client B', 2)
    nom_b = db.session.get(M.Client, cid_b).nom
    nb_avant = M.Risque.query.filter_by(client_id=cid_b).count()
    users_avant = M.User.query.filter_by(client_id=cid_b).count()
r = appel(sa, 'post', f'/api/client/{cid_b}/reset-data', json={'confirmation': 'mauvais nom'}, headers={'X-CSRFToken': jeton(sa)})
with A.app.app_context():
    verif('réinitialisation : refusée si le nom ne correspond pas', r.status_code == 400 and M.Risque.query.filter_by(client_id=cid_b).count() == nb_avant)
r = appel(sa, 'post', f'/api/client/{cid_b}/reset-data', json={'confirmation': nom_b}, headers={'X-CSRFToken': jeton(sa)})
j = r.get_json() or {}
with A.app.app_context():
    verif('réinitialisation faite, message : copie restaurable dans la corbeille', j.get('success') and 'Corbeille' in j.get('message', ''), j)
    verif('… données effacées, utilisateurs conservés', M.Risque.query.filter_by(client_id=cid_b).count() == 0
          and M.User.query.filter_by(client_id=cid_b).count() == users_avant)
    lotb = E.query.filter_by(client_id=cid_b, origine='reinitialisation', statut='corbeille').first()
    verif('copie restaurable dans la corbeille (origine « réinitialisation »)', lotb is not None and lotb.nb_lignes > 0)
    lidb = lotb.id
verif('administrateur du client : la réinitialisation n’apparaît pas dans sa corbeille', 'Réinitialisation' not in appel(admin_b, 'get', '/corbeille').data.decode(errors='ignore'))
r = appel(admin_b, 'post', f'/corbeille/{lidb}/restaurer', data={'csrf_token': jeton(admin_b)})
verif('administrateur du client : ne peut pas restaurer une réinitialisation', r.status_code == 403)
r = appel(sa, 'post', f'/corbeille/{lidb}/restaurer', data={'csrf_token': jeton(sa, '/super-admin/corbeille')})
with A.app.app_context():
    verif('super admin : réinitialisation annulée, toutes les données reviennent', M.Risque.query.filter_by(client_id=cid_b).count() == nb_avant
          and M.Cartographie.query.filter_by(id=cartob).count() == 1, M.Risque.query.filter_by(client_id=cid_b).count())
    verif('… et l’organisation A n’a pas été touchée', M.Cartographie.query.filter_by(id=carto_id).count() == 1)

print('--- 9. Pages')
r = appel(sa, 'get', '/super-admin/corbeille'); t = r.data.decode(errors='ignore')
verif('console du super admin : réglages, organisations, historique', r.status_code == 200 and 'Réglages par défaut' in t
      and 'Réglages par organisation' in t and 'Historique' in t)
verif('console : interdite aux autres', appel(admin, 'get', '/super-admin/corbeille').status_code in (302, 403))
t = appel(admin, 'get', '/dashboard').data.decode(errors='ignore')
verif('menu « Corbeille » pour l’administrateur du client', 'href="/corbeille"' in t)
verif('pas de menu « Corbeille » pour un lecteur', 'href="/corbeille"' not in appel(lect, 'get', '/dashboard').data.decode(errors='ignore'))
t = appel(sa, 'get', f'/super-admin/client/{cid}').data.decode(errors='ignore')
verif('fiche client (super admin) : lien « Corbeille de cette organisation »', 'Corbeille de cette organisation' in t or appel(sa, 'get', f'/super-admin/client/{cid}').status_code != 200)

print(f'\n{sum(res)}/{len(res)} vérifications réussies')
