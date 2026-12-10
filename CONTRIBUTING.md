Guide de contribution



Merci de contribuer à ce projet ! Voici les règles à suivre.



Workflow

Choisissez ou créez une issue et assignez-la-vous.

Créez une branche à partir de main : feature/nom-court, fix/nom-court ou docs/nom-court.

Faites des commits atomiques, avec des messages au format type: résumé (feat, fix, docs, chore, test).

Poussez votre branche et ouvrez une pull request vers main.

Attendez la revue d'au moins une personne. Corrigez ses remarques par de nouveaux commits.

Une fois approuvée, la pull request est fusionnée par son auteur.

Règles

Ne poussez jamais directement sur main.

Une pull request = un sujet, de préférence moins de 300 lignes.

Ne committez jamais de mot de passe, de clé ou de fichier .env.

Le programme doit s'exécuter avant toute demande de revue : python -m bibliotheque.main.
Tous les tests doivent passer avant toute demande de revue : python -m pytest.
Toute nouvelle fonctionnalit? ou correction de bug s'accompagne d'un test.
La couverture ne doit pas descendre sous 80 % : python -m pytest --cov=bibliotheque --cov-fail-under=80.

Signaler un problème



Ouvrez une issue en décrivant le comportement attendu, le comportement observé et les étapes pour le reproduire.

