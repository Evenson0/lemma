# Pourquoi existe-t-il une infinité de nombres premiers ?

Regarde les entiers de un à trente. En éliminant un, puis les multiples de deux, de trois et de cinq, il reste les nombres premiers. Nous savons en trouver. Mais comment savoir qu'il en existera toujours un autre ?

Prenons n'importe quelle liste finie de nombres premiers. Pas nécessairement les premiers dans l'ordre. Nous allons fabriquer un entier que chacun de ces nombres échoue à diviser.

Voici un exemple. Trente cases peuvent être rangées en rangées de deux, de trois ou de cinq. Ajoutons une seule case. Quel que soit le rangement, il reste exactement une case. Trente et un n'est divisible par aucun des trois nombres de notre liste.

En général, appelons M le produit des nombres premiers de la liste. Chaque premier divise M. Il ne peut donc diviser M plus un, sinon il diviserait leur différence, un. C'est la raison pour laquelle cette construction fonctionne quelle que soit la longueur de la liste.

Le nombre construit n'a pas besoin d'être premier. Par exemple le produit des six premiers nombres premiers, plus un, vaut trente mille trente et un. Il se factorise en cinquante-neuf fois cinq cent neuf. Ce qui compte, c'est qu'au moins un de ses diviseurs premiers est nouveau.

Tout entier supérieur à un admet un diviseur premier. Prenons un tel diviseur de notre entier construit. Il ne peut pas être dans la liste initiale. Toute liste finie de premiers est donc incomplète. Voilà pourquoi il existe une infinité de nombres premiers.