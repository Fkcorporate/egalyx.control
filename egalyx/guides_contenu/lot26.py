"""Guides — lot 26 : choisir et acheter un logiciel GRC — pages de conversion (10 articles).

Aucun prix inventé : on explique les modèles de prix et les facteurs de coût, et on renvoie vers un devis.
"""

_DEMO = ('Demander une démo d’Egalyx', '/contact')
_DEVIS = ('Demander un devis', '/contact')

ARTICLES = [
    dict(
        slug='prix-logiciel-grc',
        theme='logiciels',
        titre='Prix d’un logiciel GRC : modèles de tarification et budget',
        h1='Combien coûte un logiciel GRC ? Modèles de prix et facteurs de coût',
        description='Prix d’un logiciel GRC : abonnement SaaS ou licence sur site, nombre d’utilisateurs, modules, mise en œuvre, formation, coût total sur trois ans.',
        intro='Le prix d’un logiciel de gouvernance, risques et conformité varie fortement d’un éditeur et d’un projet à l’autre. Plutôt qu’un chiffre isolé, il faut comprendre ce que l’on paie et comparer le coût total sur plusieurs années.',
        sections=[
            ('Les modèles de tarification', """| Modèle | Principe | Pour qui |
| Abonnement SaaS | Prix mensuel ou annuel, hébergement inclus | La plupart des organisations |
| Licence sur site | Droit d’utilisation, installation chez vous | Données à garder en interne |
| Par utilisateur | Prix selon le nombre de comptes | Usage large |
| Par module | Risques, audit, conformité… | Démarrage progressif |"""),
            ('Les facteurs de coût', """- nombre d’**utilisateurs** et de profils (contributeurs, lecteurs) ;
- **modules** retenus ;
- **hébergement** (cloud ou sur site) ;
- **mise en œuvre** : paramétrage, reprise des données, formation ;
- **support** et évolutions ;
- options : intelligence artificielle, analyse de données, connecteurs."""),
            ('Calculer le coût total', """Comparez sur **trois ans** : abonnement ou licence + mise en œuvre + formation + temps interne. Mettez en face le temps gagné : consolidation, reporting, relances, préparation des missions. Voir [retour sur investissement d’un logiciel GRC](/guides/roi-logiciel-grc)."""),
            ('Chez Egalyx', """Egalyx est proposé en **abonnement** (mensuel ou annuel) et en **installation sur site**. Les modules visibles dépendent de l’abonnement ; le paiement en ligne accepte la carte et, en Afrique francophone, le **Mobile Money**, selon les moyens activés ; le virement reste possible. Le prix dépend du nombre d’utilisateurs et des modules : demandez un devis adapté à votre périmètre."""),
        ],
        faq=[
            ('Pourquoi les éditeurs n’affichent-ils pas toujours leurs prix ?', 'Parce que le prix dépend du nombre d’utilisateurs, des modules et de l’hébergement ; un devis permet de comparer sur la même base.'),
            ('Faut-il prévoir un budget de mise en œuvre ?', 'Oui : paramétrage, reprise des données et formation, même s’ils sont limités avec un outil prêt à l’emploi.'),
            ('Peut-on payer par Mobile Money ?', 'Oui avec Egalyx en Afrique francophone, selon les moyens de paiement activés.'),
        ],
        retenir='Comparez les logiciels GRC sur le coût total à trois ans (abonnement ou licence, mise en œuvre, formation, temps interne), face au temps réellement gagné.',
        liens=['roi-logiciel-grc', 'logiciel-grc-comparatif-criteres', 'logiciel-grc-on-premise-ou-saas'],
        page_produit=_DEVIS,
    ),
    dict(
        slug='prix-logiciel-audit-interne',
        theme='logiciels',
        titre='Prix d’un logiciel d’audit interne',
        h1='Quel budget pour un logiciel d’audit interne ?',
        description='Budget d’un logiciel d’audit interne : nombre d’auditeurs, audités, modules (analyse de données, IA), hébergement, formation, et gains de temps à mettre en face.',
        intro='Pour une fonction d’audit, la question du prix se pose face à une alternative bien connue : les dossiers partagés et le traitement de texte, gratuits en apparence. Le bon calcul compare l’abonnement au temps passé à préparer, documenter, rédiger et relancer.',
        sections=[
            ('Ce qui fait varier le prix', """- nombre d’**auditeurs** (utilisateurs complets) ;
- nombre d’**audités** qui répondent aux rapports et suivent leurs recommandations ;
- modules : **analyse de données**, **audit continu**, **IA** ;
- hébergement cloud ou sur site ;
- formation de l’équipe."""),
            ('Où se trouvent les gains', """| Tâche | Avant | Avec un logiciel |
| Programme de travail | Rédigé de zéro | Proposé à partir des risques |
| Constats | Mise en forme manuelle | Structurés à partir des notes |
| Rapport | Copier-coller, versions | Généré, circuit de validation |
| Suivi des recommandations | Tableur et relances | Registre et relances automatiques |
| Reporting au comité | Plusieurs jours | Indicateurs calculés |"""),
            ('Un exemple de raisonnement', """Si un logiciel fait gagner ne serait-ce que trois jours par mission sur dix missions par an, ce sont trente jours d’auditeur récupérés, à comparer au coût annuel de l’outil. Faites le calcul avec vos propres chiffres ; voir [ROI d’un logiciel GRC](/guides/roi-logiciel-grc)."""),
            ('Chez Egalyx', """Le module d’audit interne couvre l’univers, le programme, les missions, le rapport, le suivi des recommandations et la qualité ; l’analyse de données et l’IA s’activent selon vos besoins. Demandez un devis selon le nombre d’auditeurs et d’audités."""),
        ],
        faq=[
            ('Les audités doivent-ils avoir une licence ?', 'Ils ont besoin d’un accès pour répondre et suivre leurs recommandations ; le modèle de prix dépend de l’éditeur.'),
            ('L’analyse de données est-elle incluse ?', 'C’est souvent un module à part ; chez Egalyx, il est activé sur demande.'),
            ('Comment justifier le budget ?', 'En chiffrant le temps gagné par mission et sur le reporting, et la meilleure couverture des risques.'),
        ],
        retenir='Le budget d’un logiciel d’audit se justifie par le temps gagné sur préparation, rédaction, suivi et reporting ; faites le calcul par mission avec vos chiffres.',
        liens=['prix-logiciel-grc', 'logiciel-audit-interne', 'roi-logiciel-grc'],
        page_produit=_DEVIS,
    ),
    dict(
        slug='prix-logiciel-gestion-des-risques',
        theme='logiciels',
        titre='Prix d’un logiciel de gestion des risques',
        h1='Quel budget pour un logiciel de gestion des risques et de cartographie ?',
        description='Budget d’un logiciel de gestion des risques : périmètre, nombre d’évaluateurs, entités, modules (KRI, incidents, PCA), hébergement, comparaison avec Excel.',
        intro='Un logiciel de gestion des risques se paie rarement par la seule cartographie : sa valeur vient du lien avec les incidents, les KRI, les contrôles et le reporting. Le budget dépend donc du périmètre que vous voulez couvrir.',
        sections=[
            ('Définir le périmètre', """| Niveau | Contenu |
| Socle | Cartographie, évaluation, matrice, plans d’action |
| Pilotage | KRI, incidents, tableau de bord stratégique, rapport au comité |
| Élargi | Contrôle interne, continuité d’activité, conformité |"""),
            ('Les facteurs de coût', """- nombre d’**évaluateurs** et de **propriétaires de risques** ;
- nombre d’**entités** (pays, filiales) ;
- modules complémentaires ;
- reprise des données existantes ;
- hébergement."""),
            ('Comparer avec l’existant', """Le coût caché d’Excel : consolidation entre entités, relances, contrôle des versions, préparation du comité. Pour une organisation multi-entités, ce temps dépasse souvent le prix d’un abonnement. Voir [Excel ou logiciel](/guides/cartographie-des-risques-excel-ou-logiciel)."""),
            ('Chez Egalyx', """Egalyx couvre la cartographie, les dispositifs de maîtrise, les KRI, les incidents, les plans d’action, le tableau de bord stratégique et le rapport au comité, avec des modules complémentaires (contrôle interne, audit, conformité, continuité). Un devis est établi selon le nombre d’utilisateurs et les modules."""),
        ],
        faq=[
            ('Peut-on commencer par la cartographie seule ?', 'Oui, un démarrage par module limite l’investissement initial.'),
            ('Le prix augmente-t-il avec le nombre de risques ?', 'En général non : il dépend surtout des utilisateurs et des modules.'),
            ('La reprise de notre Excel est-elle facturée ?', 'Avec un import automatique, la reprise est rapide ; renseignez-vous sur l’accompagnement souhaité.'),
        ],
        retenir='Le budget dépend du périmètre (socle, pilotage, élargi), du nombre d’utilisateurs et d’entités ; comparez-le au temps caché passé à consolider des tableurs.',
        liens=['prix-logiciel-grc', 'logiciel-gestion-des-risques', 'cartographie-des-risques-excel-ou-logiciel'],
        page_produit=_DEVIS,
    ),
    dict(
        slug='roi-logiciel-grc',
        theme='logiciels',
        titre='Retour sur investissement d’un logiciel GRC',
        h1='Calculer le retour sur investissement d’un logiciel GRC',
        description='Calculer le ROI d’un logiciel GRC : temps gagné, pertes évitées, coût de non-conformité, meilleure couverture d’audit ; méthode et exemple de calcul.',
        intro='Une direction financière demandera toujours : qu’est-ce que cela rapporte ? Le retour sur investissement d’un logiciel GRC se mesure surtout en temps gagné, mais aussi en pertes et sanctions évitées. Voici une méthode simple et défendable.',
        sections=[
            ('Les sources de gain', """| Source | Comment la mesurer |
| Temps de consolidation et de reporting | Jours par trimestre |
| Préparation et rédaction des missions | Jours par mission |
| Relances et suivi des actions | Heures par mois |
| Pertes détectées par l’analyse de données | Montants récupérés ou évités |
| Sanctions évitées | Risque réglementaire réduit (à estimer prudemment) |"""),
            ('Une méthode en 4 étapes', """1. Mesurer le temps actuel sur 3 ou 4 tâches récurrentes.
2. Estimer le gain avec l’outil, prudemment (30 à 50 %, à valider en démonstration).
3. Valoriser au coût journalier des équipes.
4. Comparer au coût total annuel du logiciel."""),
            ('Exemple chiffré (à adapter)', """| Poste | Jours gagnés par an |
| Reporting trimestriel | 4 × 3 = 12 |
| Missions d’audit (10 × 3 jours) | 30 |
| Suivi des recommandations | 10 |
| **Total** | **52 jours** |

52 jours au coût journalier de vos équipes donnent l’ordre de grandeur du gain annuel, hors pertes évitées."""),
            ('Les bénéfices non chiffrés', """Meilleure couverture des risques, traçabilité pour le régulateur, continuité en cas de départ d’un collaborateur, crédibilité devant le comité. Voir [business case pour la direction](/guides/business-case-logiciel-grc-direction)."""),
        ],
        faq=[
            ('Le ROI d’un logiciel GRC est-il rapide ?', 'Souvent dès la première année si le temps gagné sur le reporting et les missions est réel ; mesurez-le avant et après.'),
            ('Faut-il compter les pertes évitées ?', 'Oui mais prudemment, en ne retenant que des montants documentés.'),
            ('Comment rendre le calcul crédible ?', 'En partant de temps mesurés et en validant les gains lors d’une démonstration ou d’un pilote.'),
        ],
        retenir='Mesurez le temps actuel sur quelques tâches récurrentes, estimez prudemment le gain, valorisez-le et comparez au coût total ; ajoutez les pertes évitées documentées.',
        liens=['business-case-logiciel-grc-direction', 'prix-logiciel-grc', 'essai-pilote-logiciel-grc'],
        page_produit=_DEMO,
    ),
    dict(
        slug='demo-logiciel-grc-preparer',
        theme='logiciels',
        titre='Préparer la démonstration d’un logiciel GRC',
        h1='Démo d’un logiciel GRC : comment la préparer pour vraiment comparer',
        description='Préparer une démo de logiciel GRC : scénarios issus de vos cas réels, participants, questions à poser, grille d’évaluation, pièges à éviter.',
        intro='Une démonstration commerciale montre toujours le meilleur de l’outil. Pour comparer réellement, c’est à vous d’imposer le scénario : vos risques, vos contrôles, votre rapport. Une heure bien préparée vaut mieux que trois démos génériques.',
        sections=[
            ('Envoyer vos scénarios à l’avance', """1. Importer un extrait de votre cartographie Excel.
2. Évaluer un risque avec validation par un tiers.
3. Déclarer un incident et le relier à un risque.
4. Créer une mission d’audit, un constat, le rapport.
5. Suivre une recommandation en retard.
6. Produire le rapport au comité."""),
            ('Les questions à poser', """- Que faut-il paramétrer avant de démarrer ?
- Comment sont gérés les droits par direction ?
- Où sont hébergées les données ? Une installation sur site est-elle possible ?
- Que fait l’IA, que reçoit-elle, peut-on la couper ?
- Comment récupère-t-on toutes ses données en fin de contrat ?
- Quel support, dans quelle langue ?"""),
            ('La grille d’évaluation', """| Critère | Note sur 5 |
| Simplicité pour un opérationnel | |
| Adéquation à votre méthode | |
| Reporting | |
| Sécurité et hébergement | |
| Coût total | |
| Qualité de l’accompagnement | |

Voir la [grille de comparaison des logiciels GRC](/guides/logiciel-grc-comparatif-criteres)."""),
            ('Qui inviter', """Le futur administrateur, un opérationnel qui saisira des incidents, un auditeur, et si possible un représentant de la DSI. Leurs avis divergent souvent sur la simplicité : c’est précieux."""),
        ],
        faq=[
            ('Combien de temps doit durer une démo ?', 'Une heure à une heure et demie sur vos scénarios suffit pour se faire un avis.'),
            ('Faut-il envoyer nos données ?', 'Un extrait anonymisé suffit pour tester l’import et la restitution.'),
            ('Combien d’éditeurs comparer ?', 'Trois à quatre au plus, après une première sélection sur la couverture fonctionnelle.'),
        ],
        retenir='Imposez vos scénarios réels, invitez de futurs utilisateurs, posez les questions de sécurité et de réversibilité, et notez chaque démo sur la même grille.',
        liens=['logiciel-grc-comparatif-criteres', 'essai-pilote-logiciel-grc', 'modele-cahier-des-charges-logiciel-grc'],
        page_produit=_DEMO,
    ),
    dict(
        slug='essai-pilote-logiciel-grc',
        theme='logiciels',
        titre='Tester un logiciel GRC en pilote avant de s’engager',
        h1='Pilote d’un logiciel GRC : tester en conditions réelles avant de décider',
        description='Mener un pilote de logiciel GRC : périmètre, durée, utilisateurs, critères de succès, données, bilan, et décision de généralisation.',
        intro='Une démonstration montre l’outil ; un pilote montre votre organisation dans l’outil. Quelques semaines sur un périmètre réduit suffisent pour vérifier l’adoption, la qualité du reporting et l’effort réel de mise en œuvre.',
        sections=[
            ('Cadrer le pilote', """| Élément | Exemple |
| Périmètre | Une direction, sa cartographie et ses incidents |
| Durée | 4 à 8 semaines |
| Utilisateurs | 5 à 15 personnes |
| Données | Cartographie existante importée |
| Livrable | Rapport au comité de la direction pilote |"""),
            ('Les critères de succès', """- les opérationnels saisissent sans aide après une courte formation ;
- la cartographie est reprise sans ressaisie ;
- le rapport au comité est produit sans retraitement ;
- le temps passé baisse sur au moins une tâche mesurée ;
- le support répond dans des délais acceptables."""),
            ('Avec Egalyx', """Une organisation de démonstration permet de découvrir l’outil, puis un pilote peut démarrer sur vos données : import de la cartographie Excel, bibliothèque de risques, campagne d’évaluation, incidents, rapport au comité. L’assistant et le centre d’aide intégré réduisent le besoin de formation."""),
            ('Le bilan', """Rédigez un bilan court : critères atteints, difficultés, ajustements, estimation du déploiement complet. Il nourrit le [business case](/guides/business-case-logiciel-grc-direction) et le [plan de déploiement](/guides/deployer-logiciel-grc-etapes)."""),
        ],
        faq=[
            ('Combien de temps doit durer un pilote ?', 'Quatre à huit semaines, le temps d’un cycle complet sur un périmètre restreint.'),
            ('Les données du pilote sont-elles conservées ?', 'Elles peuvent servir de base au déploiement si vous poursuivez ; à préciser avec l’éditeur.'),
            ('Qui doit piloter le pilote ?', 'Le futur administrateur, avec un sponsor de la direction.'),
        ],
        retenir='Un pilote de quelques semaines sur un périmètre réel, avec des critères de succès mesurables, vaut mieux que plusieurs démonstrations.',
        liens=['demo-logiciel-grc-preparer', 'deployer-logiciel-grc-etapes', 'business-case-logiciel-grc-direction'],
        page_produit=_DEMO,
    ),
    dict(
        slug='business-case-logiciel-grc-direction',
        theme='logiciels',
        titre='Convaincre la direction d’investir dans un logiciel GRC',
        h1='Business case : convaincre la direction d’investir dans un logiciel GRC',
        description='Construire le business case d’un logiciel GRC pour la direction : problème, options, coûts, gains, risques du statu quo, plan de mise en œuvre.',
        intro='Le risk manager ou le directeur de l’audit sait que l’outil lui manque ; la direction, elle, voit une dépense. Un business case structuré transforme le besoin en décision d’investissement.',
        sections=[
            ('La structure en une page', """1. **Le problème** : ce qui coûte aujourd’hui (temps, erreurs, retards, exposition).
2. **Les options** : statu quo, amélioration des tableurs, logiciel.
3. **Les coûts** : coût total sur trois ans.
4. **Les gains** : temps, pertes évitées, conformité.
5. **Les risques** du projet et du statu quo.
6. **Le plan** : pilote, déploiement, jalons.
7. **La décision attendue**."""),
            ('Des arguments qui parlent à la direction', """| Argument | Exemple |
| Visibilité | Tableau de bord des risques et rapport au comité à jour |
| Conformité | Historique et preuves exigés par le régulateur |
| Efficacité | Jours gagnés par mission et par trimestre |
| Continuité | Savoir non dépendant d’une personne |
| Image | Professionnalisme devant le conseil et les auditeurs |"""),
            ('Le risque du statu quo', """Fichiers multiples, recommandations oubliées, constat d’un inspecteur sur l’absence de traçabilité, départ du seul collaborateur qui maîtrisait le tableur : le coût de ne rien faire doit apparaître clairement."""),
            ('Les pièces à joindre', """[Calcul de ROI](/guides/roi-logiciel-grc), comparatif d’éditeurs ([grille](/guides/logiciel-grc-comparatif-criteres)), bilan du [pilote](/guides/essai-pilote-logiciel-grc) s’il a eu lieu, devis."""),
        ],
        faq=[
            ('Quelle longueur pour un business case ?', 'Une page de synthèse et quelques annexes suffisent.'),
            ('Faut-il un pilote avant ?', 'C’est un argument fort : il remplace des promesses par des résultats observés.'),
            ('Qui doit porter le dossier ?', 'Le responsable de la fonction concernée, avec un sponsor au comité de direction.'),
        ],
        retenir='Présentez le problème, les options, le coût total, les gains mesurés et le risque du statu quo, en une page, avec ROI et bilan de pilote en annexe.',
        liens=['roi-logiciel-grc', 'essai-pilote-logiciel-grc', 'prix-logiciel-grc'],
        page_produit=_DEMO,
    ),
    dict(
        slug='appel-d-offres-logiciel-grc',
        theme='logiciels',
        titre='Appel d’offres pour un logiciel GRC : méthode',
        h1='Lancer un appel d’offres (DAO, RFP) pour un logiciel GRC',
        description='Organiser un appel d’offres pour un logiciel GRC : cahier des charges, critères, pondération, démonstration, références, sécurité, contrat et réversibilité.',
        intro='Banques, assurances, établissements publics et grands groupes achètent souvent leur logiciel GRC par appel d’offres. Bien préparé, il permet de comparer objectivement ; mal préparé, il favorise l’offre la mieux rédigée plutôt que la mieux adaptée.',
        sections=[
            ('Les étapes', """1. Expression des besoins avec les futurs utilisateurs.
2. [Cahier des charges](/guides/modele-cahier-des-charges-logiciel-grc) : périmètre, exigences, volumétrie.
3. Critères et pondération publiés.
4. Questions des candidats et réponses à tous.
5. Analyse des offres.
6. Démonstration sur scénarios imposés.
7. Attribution et négociation du contrat."""),
            ('Les critères habituels', """| Critère | Poids indicatif |
| Couverture fonctionnelle | 30 à 40 % |
| Démonstration et ergonomie | 15 à 20 % |
| Sécurité et hébergement | 10 à 15 % |
| Références et capacité de l’éditeur | 10 % |
| Accompagnement et support | 10 % |
| Prix | 20 à 30 % |"""),
            ('Les clauses à ne pas oublier', """- **réversibilité** : export complet des données dans un format exploitable ;
- **sécurité** : cloisonnement, chiffrement, sauvegardes, journal ;
- **hébergement** et localisation des données ;
- **niveaux de service** et support ;
- **évolution** des prix ;
- propriété des données et des paramétrages."""),
            ('Pour les éditeurs comme Egalyx', """Egalyx répond aux appels d’offres GRC avec une démonstration sur les scénarios du cahier des charges, en SaaS ou en installation sur site, et une documentation de sécurité. Voir [démo à préparer](/guides/demo-logiciel-grc-preparer)."""),
        ],
        faq=[
            ('Faut-il une démonstration dans l’appel d’offres ?', 'Oui, sur des scénarios imposés et identiques pour tous les candidats.'),
            ('Quel poids pour le prix ?', 'Souvent 20 à 30 % : un prix bas ne compense pas un outil inadapté.'),
            ('Qu’est-ce que la réversibilité ?', 'La garantie de récupérer toutes vos données dans un format exploitable en fin de contrat.'),
        ],
        retenir='Un bon appel d’offres GRC part des besoins des utilisateurs, publie ses critères, impose une démonstration sur scénarios et verrouille réversibilité et sécurité.',
        liens=['modele-cahier-des-charges-logiciel-grc', 'logiciel-grc-comparatif-criteres', 'demo-logiciel-grc-preparer'],
        page_produit=_DEMO,
    ),
    dict(
        slug='logiciel-grc-hebergement-securite-donnees',
        theme='logiciels',
        titre='Sécurité et hébergement des données d’un logiciel GRC',
        h1='Logiciel GRC : les questions de sécurité et d’hébergement à poser',
        description='Sécurité d’un logiciel GRC : cloisonnement des clients, droits, double authentification, SSO, chiffrement, journal, sauvegardes, hébergement cloud ou sur site.',
        intro='Un logiciel GRC concentre les données les plus sensibles : fraudes, constats d’audit, signalements, risques majeurs. Avant de choisir, la DSI et le responsable sécurité doivent obtenir des réponses précises à quelques questions essentielles.',
        sections=[
            ('Les questions à poser', """| Thème | Question |
| Cloisonnement | Un client peut-il voir les données d’un autre ? |
| Droits | Les accès sont-ils contrôlés par module et par permission ? |
| Authentification | Double authentification ? Connexion Microsoft ou Google ? |
| Chiffrement | Les secrets et données sensibles sont-ils chiffrés ? |
| Traçabilité | Les actions sensibles sont-elles journalisées ? |
| Sauvegardes | Fréquence, restauration testée ? |
| Hébergement | Cloud, localisation, installation sur site possible ? |
| IA | Quelles données partent vers l’IA ? |"""),
            ('Les réponses d’Egalyx', """- **Cloisonnement** : chaque organisation ne voit que ses propres données.
- **Droits** par module et par permission, modèles de permissions, sessions ouvertes visibles.
- **Double authentification** (2FA) et **SSO** Microsoft ou Google si l’organisation l’active.
- **Secrets chiffrés** (2FA, signalements), identifiants des connecteurs chiffrés et jamais réaffichés.
- **Journal d’activité** : qui a fait quoi.
- **Sauvegardes** régulières par l’exploitant ; corbeille pour restaurer un élément supprimé.
- **SaaS ou installation sur site**.
- **IA** optionnelle, données personnelles masquées avant envoi."""),
            ('La protection des données personnelles', """Le logiciel traite des données personnelles (utilisateurs, lanceurs d’alerte, tiers) : inscrivez-le au registre des traitements et vérifiez les engagements contractuels de l’éditeur. Voir [registre RGPD](/guides/rgpd-registre-des-traitements) et [loi ivoirienne et ARTCI](/guides/protection-donnees-personnelles-cote-d-ivoire-artci)."""),
            ('Cloud ou sur site ?', """Voir [SaaS ou sur site](/guides/logiciel-grc-on-premise-ou-saas) et [installation sur site sous licence](/guides/logiciel-grc-on-premise-licence)."""),
        ],
        faq=[
            ('Mes données sont-elles visibles par les autres clients ?', 'Non, chaque organisation est cloisonnée.'),
            ('Peut-on imposer la double authentification ?', 'Oui, la 2FA est disponible ; la connexion Microsoft ou Google peut aussi être activée.'),
            ('Peut-on héberger le logiciel chez nous ?', 'Oui, Egalyx propose une installation sur site.'),
        ],
        retenir='Exigez cloisonnement, droits fins, 2FA, chiffrement des secrets, journal, sauvegardes et le choix de l’hébergement ; vérifiez aussi ce que reçoit l’IA.',
        liens=['logiciel-grc-on-premise-ou-saas', 'ia-grc-confidentialite-donnees', 'logiciel-grc-on-premise-licence'],
        page_produit=_DEMO,
    ),
    dict(
        slug='application-mobile-grc',
        theme='logiciels',
        titre='Application mobile GRC : signaler, suivre, valider depuis son téléphone',
        h1='Logiciel GRC sur mobile : ce que l’on peut faire depuis son téléphone',
        description='Utiliser un logiciel GRC sur téléphone : installer l’application, déclarer un incident, voir ses tâches de la semaine, suivre ses actions, recevoir les notifications.',
        intro='Les incidents se produisent sur le terrain, pas devant un ordinateur. Un responsable d’agence, un chef de chantier ou un contrôleur doit pouvoir signaler, consulter ses tâches et valider depuis son téléphone, sans application compliquée à déployer.',
        sections=[
            ('Les usages mobiles utiles', """- **déclarer un incident** sur le moment ;
- voir **ses tâches et échéances** de la semaine ;
- mettre à jour l’avancement d’un **plan d’action** ;
- saisir une **mesure de KRI** ;
- recevoir les **notifications** (relances, validations) ;
- consulter un **tableau de bord**."""),
            ('Avec Egalyx', """Egalyx s’installe comme une **application** depuis le navigateur, sans passer par un magasin d’applications : icône sur l’écran d’accueil, plein écran, ouverture sur **Ma semaine** et raccourci **Signaler un incident**. Sur Android (Chrome) : menu → Installer l’application ; sur iPhone (Safari) : Partager → Sur l’écran d’accueil. Les notifications et l’assistant restent accessibles."""),
            ('Pourquoi sans magasin d’applications', """| Avantage | Explication |
| Déploiement immédiat | Pas de validation par un magasin, pas de gestion de flotte |
| Toujours à jour | Même version que sur ordinateur |
| Mêmes droits | Les permissions s’appliquent à l’identique |"""),
            ('Aller plus loin', """Voir [logiciel de gestion des incidents](/guides/logiciel-gestion-des-incidents) et [plans d’action](/guides/logiciel-gestion-plans-d-action)."""),
        ],
        faq=[
            ('Faut-il télécharger une application sur un magasin ?', 'Non, Egalyx s’installe depuis le navigateur du téléphone.'),
            ('Peut-on déclarer un incident depuis le téléphone ?', 'Oui, un raccourci « Signaler un incident » est prévu.'),
            ('Les droits sont-ils les mêmes que sur ordinateur ?', 'Oui, l’application mobile applique les mêmes permissions.'),
        ],
        retenir='Sur mobile, l’essentiel est de signaler un incident, voir ses tâches et mettre à jour ses actions ; une application installable depuis le navigateur évite tout déploiement complexe.',
        liens=['logiciel-gestion-des-incidents', 'logiciel-gestion-plans-d-action', 'deployer-logiciel-grc-etapes'],
        page_produit=_DEMO,
    ),
]
