# L’identité du tournoi toutes rondes

Imagine quatre joueurs. Le premier remporte tous ses matchs. Les trois autres ne gagnent qu'une fois chacun. Et pourtant, les sommes des carrés de leurs victoires et de leurs défaites sont exactement égales. Pourquoi ?

Dessinons les joueurs. Une flèche relie le gagnant au perdant. A bat les trois autres. B bat C, C bat D, et D bat B. Chaque paire joue exactement une fois. Aucun match nul.

Les flèches qui sortent donnent les victoires. Celles qui entrent donnent les défaites. A gagne trois fois, sans jamais perdre. Les autres gagnent une fois et perdent deux fois. Les distributions sont très différentes.

Représentons chaque score par un carré. Les victoires donnent neuf cases et trois petites cases. Les défaites donnent trois carrés de quatre cases. Douze dans les deux cas. Ce n'est pas une coïncidence.

Dans un tournoi quelconque de n joueurs, chacun dispute exactement n moins un matchs. Les victoires et les défaites se partagent donc une longueur constante. Si l'une augmente, l'autre diminue d'autant.

Prenons deux carrés, de côtés trois et deux. Retirons le petit du grand. Les cinq cases restantes se réarrangent en rectangle. En général, ses côtés sont la différence et la somme des deux longueurs. Si les défaites dominent, cette aire est comptée négativement.

Cette somme des longueurs est toujours n moins un. Additionnons les différences d'aires signées de tous les joueurs. Le facteur commun sort de la somme. Notre problème de carrés est devenu un problème de comptage.

Chaque flèche crée exactement une victoire à son origine et une défaite à son extrémité. Les totaux sont donc égaux. Leur différence vaut zéro. C'est déjà une preuve complète, même s'il n'y a qu'un joueur.

Une matrice de tournoi permet de voir les victoires et les défaites simultanément. Une case bleue à la ligne du gagnant et à la colonne du perdant représente un seul match. Les lignes comptent les victoires et les colonnes les défaites. On compte exactement les mêmes cases deux fois, donc les totaux sont égaux.

Choisissons trois joueurs. Il n'existe que deux configurations, à permutation près. Un cycle, où chacun gagne une fois. Ou une hiérarchie, où un joueur bat les deux autres et un autre perd contre les deux autres. Le cycle contribue zéro aux deux comptages de paires. La hiérarchie contribue une fois à chacun.

Un carré compte les paires ordonnées de matchs. Sur la diagonale, on choisit deux fois le même match. Hors diagonale, chaque paire de matchs distincts apparaît deux fois. Les paires distinctes correspondent aux triples précédents. Comme les totaux simples et les totaux de paires sont égaux, les sommes de carrés le sont aussi.

Attention. Les cubes ne vérifient pas cette identité. Dans notre exemple, les victoires donnent trente, les défaites vingt-quatre. Le carré possède précisément la structure dont nous avions besoin.

Une contrainte locale. Un comptage global. Et une identité surprenante devient inévitable. La prochaine fois que tu rencontres une somme de carrés, demande-toi ce que ces carrés comptent. Voilà la beauté de ce problème du Putnam de mille neuf cent soixante-cinq.