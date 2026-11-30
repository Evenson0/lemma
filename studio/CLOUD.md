# Production cloud / Cloud production

No local installation is required. The public library is at https://evenson0.github.io/lemma/ .

## Request a new production
Add a bilingual episode JSON in studio/episodes/ and register it in catalogue.json. Set studio/request.json with an array of 1–10 episode IDs, language (both/fr/en), format, quality, voice, renderer and a request ID. A push to main changing studio files starts the workflow. Manual production is also possible via GitHub Actions. All dependencies are installed on hosted Ubuntu.

## Outputs
- Every successful render: temporary ZIP artifact (MP4, SRT, transcript, metadata, credits), retained 90 days.
- Final Manim/Piper renders on main: persistent GitHub Release assets, one release per episode. The website detects these assets via the public GitHub API. Drafts and alternate voice previews are not published.
- No automatic upload to social media. Review results before sharing.

## Français
Aucun logiciel à installer. Modifier la demande de production sur GitHub suffit. Les films finaux sont hébergés dans les publications GitHub; le site les affiche avec les démonstrations et transcriptions. Les anciennes vidéos et anciens codes sont dans archived/. Les sous-titres SRT sont téléchargeables séparément. L'accès aux serveurs et les limites restent soumis à GitHub. Si une voix ou un rendu échoue, consulter les logs Actions; aucune publication n'est effectuée par le job de publication tant que les rendus demandés n'ont pas réussi.
