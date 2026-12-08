# Tvoj lasten generator memekov!

Tole je moj memek generator. Čist simpl:

- naložiš sliko
- napišeš zgornji pa spodnji tekst
- klikneš gumb **MEMIFICIRAJ**
- čez 2 sekunde dobiš svoj lastni memek

Kako zaženeš docker (vsaj tako sem ga jaz):

- docker build -t generator-memekov .
- docker run -p 5001:5000 generator-memekov
- odpreš http://localhost:5001
