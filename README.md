# Domotique Maison

Maquette d’un tableau de bord domotique en lecture seule pour des équipements IKEA, Leroy Merlin et Tado.

La première version utilise des données simulées et clairement identifiées comme telles. Elle ne se connecte à aucun équipement réel et ne permet aucune commande.

## Maquette

- Page d’accueil : `/dashboard`
- API de consultation : `GET /api/v1/dashboard`
- Six équipements simulés sont stockés dans Postgres et regroupés par pièce dans l’interface.

## Développement

```bash
bun run install-all
mistral dev
```

Les vérifications principale sont `bun run check` et les tests Python de l’API et de la migration.
