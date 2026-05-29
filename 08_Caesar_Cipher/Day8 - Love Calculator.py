def calculate_love_score(name1, name2):
    """
    Arvutab kahe nime vahelise armastuse skoori,
    kontrollides tähtede 'TRUE' ja 'LOVE' esinemist.
    """
    # 1. SAMM: Ühenda nimed ja teisenda kõik väiketähtedeks (nagu harjutus nõuab)
    combined_names = name1.lower() + name2.lower()

    # --- TRUE skoor ---

    # 2. SAMM: Kontrolli 'TRUE' tähti
    t_count = combined_names.count('t')
    r_count = combined_names.count('r')
    u_count = combined_names.count('u')
    e_count = combined_names.count('e')

    # Liida need kokku ja teisenda see stringiks
    true_score = str(t_count + r_count + u_count + e_count)

    # --- LOVE skoor ---

    # 3. SAMM: Kontrolli 'LOVE' tähti
    l_count = combined_names.count('l')
    o_count = combined_names.count('o')
    v_count = combined_names.count('v')
    e_count_love = combined_names.count('e')  # 'E' esinemist kontrollitakse uuesti

    # Liida need kokku ja teisenda see stringiks
    love_score = str(l_count + o_count + v_count + e_count_love)

    # 4. SAMM: Kombineeri tulemused
    # Kombineerime kaks stringi (nt "5" ja "3") üheks stringiks "53"
    final_score_str = true_score + love_score

    # 5. SAMM: Prindi tulemus
    # Harjutuse väljundinõuete täitmiseks tagastame selle täisarvuna
    final_score_int = int(final_score_str)

    print(final_score_int)

    # Kuigi ülesanne palub printida, on hea tava ka tagastada väärtus:
    return final_score_int


name1 = input("Anna esimene nimi: ")
name2 = input("Anna teine nimi: ")
calculate_love_score(name1, name2)