def paires_somme_cible(arr, n):
    if not arr or len(arr) < 2:
        return []
    vus = set()
    paires = set()

    for nbre in arr:
        complement = n - nbre

        if complement in vus:
            paire = tuple(sorted((nbre, complement)))
            paires.add(paire)

        vus.add(nbre)

    return [list(paire) for paire in paires]