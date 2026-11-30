# Lemma Studio — cloud production / Production sur GitHub

No local installation / Aucune installation locale.

1. Open https://github.com/Evenson0/lemma/actions/workflows/lemma-studio.yml
2. Select **Run workflow**, branch **main**.
3. Choose the episode ID, language (both/fr/en), format, quality, voice, renderer.
4. Click **Run workflow**. GitHub installs dependencies on its hosted Ubuntu runner.
5. Open the run after both requested jobs succeed. Download ZIPs under **Artifacts**. Each contains MP4, SRT, transcript, metadata and credits.

Pushes changing studio files on main automatically render the episode selected in studio/request.json in both languages. To launch a new episode without a manual button, commit its manifest and update request.json together; change request_id to rerun the same episode. The manual workflow remains optional. No API key or paid voice subscription is required. Public repository standard hosted runners are normally free; usage and retention remain subject to GitHub limits. Artifacts expire after 90 days; download them for permanent use. No automatic YouTube publication and no videos committed to Git by the workflow.

## French / Français

Tout est exécuté sur GitHub, y compris Python, LaTeX, Manim, FFmpeg et Piper. Le mode Piper est une voix neuronale locale au serveur; eSpeak est une solution de secours robotique. Le rendu horizontal final est 1920 × 1080; le vertical est 1080 × 1920. Le mode preview est plus simple. Vérifier le résultat avant publication, notamment la prononciation des expressions mathématiques. Le code original et les anciens MP4 sont conservés. Les fichiers créés par le workflow ne sont pas publiés sur YouTube.

## Credits
See [VOICE_CREDITS.md](VOICE_CREDITS.md). Review the model cards and attribution before publication.
