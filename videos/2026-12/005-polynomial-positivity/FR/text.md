# Pourquoi ce polynôme ne peut pas être négatif

Soit f de x un polynôme à coefficients réels. Supposons que f de x plus sa dérivée soit strictement positif pour tout nombre réel x. Démontrer que f de x est strictement positif pour tout nombre réel x.

Représentons la hauteur et la pente d'une courbe. Pourrait-elle passer sous l'axe horizontal malgré notre hypothèse ? Nous allons examiner cette possibilité et découvrir une contradiction.

Si f est constant, sa dérivée est nulle et l'hypothèse donne immédiatement le résultat. Sinon, la dérivée a un degré plus petit. Ainsi f et f plus f prime ont le même terme dominant. Puisque le second est positif partout, son degré est pair et son coefficient dominant positif. Les deux extrémités de f tendent donc vers plus l'infini.

Imaginons d'abord que la courbe touche l'axe horizontal en une racine multiple. La hauteur et la pente sont toutes les deux nulles. Leur somme vaut zéro, en contradiction avec l'hypothèse strictement positive. Toute racine réelle éventuelle est donc simple.

Supposons maintenant qu'il existe des racines réelles. Comme les deux extrémités sont positives et que toutes les racines sont simples, leur nombre est pair. Entre les deux premières racines, la courbe change de signe et devient négative. Nous allons utiliser cette vallée contre notre hypothèse.

Aux deux racines, la hauteur est la même : zéro. Le théorème de Rolle garantit un point entre elles où la pente est nulle. Une tangente horizontale apparaît dans la vallée. Mais la hauteur de ce point est strictement négative.

À ce point, la somme de la hauteur et de la pente est simplement la hauteur, négative. Impossible, car la somme devait être positive partout. Il n'existe donc aucune racine réelle. Comme le polynôme est positif aux extrémités, la continuité l'empêche de devenir négatif ou nul.

Il existe même un raccourci. Puisque f tend vers plus l'infini aux deux extrémités, il atteint un minimum global en un point m. En ce point, sa dérivée est nulle. L'hypothèse donne f de m strictement positif. Et chaque valeur de f est au moins aussi grande que ce minimum. Voilà une deuxième preuve, sans compter les racines.

Prenons la famille x carré plus c. Sa somme avec sa dérivée vaut x plus un au carré, plus c moins un. La condition est donc exactement c strictement supérieur à un. En déplaçant les deux paraboles vers le haut, on voit que lorsque la seconde est strictement positive partout, la première l'est aussi. Ce n'est qu'un exemple : la preuve précédente vaut pour tout polynôme réel.

Une simple condition sur la hauteur et la pente impose une propriété globale à toute la courbe. C'est la beauté du théorème de Rolle et du minimum. Un problème, deux preuves, une seule idée géométrique.