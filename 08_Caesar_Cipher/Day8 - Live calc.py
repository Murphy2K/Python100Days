def life_in_weeks(age):
    # 1. Arvuta, mitu aastat on jäänud
    years_left = 90 - age

    # 2. Arvuta, mitu nädalat see teeb (kasutades 52 nädalat aastas)
    weeks_left = years_left * 52

    # 3. Prindi tulemus nõutud formaadis (kasutades f-stringi)
    # Tulemus peab olema täisarv (nädalate arv)
    print(f"You have {weeks_left} weeks left.")

age = int(input("Kui vana sa oled?: "))
life_in_weeks(age)