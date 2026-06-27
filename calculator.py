def calculator_of_user (weigth,heigth,age,gender):
    if gender == "Male":
        bmr = 88.36 + (13.4 * weigth) + (4.8 * heigth) - (5.7 * age)
    elif gender == "Female":
        bmr = 447.6 + (9.2 * weigth) + (3.1 * heigth) - (4.3 * age)
    else:
        "inserta tus datos correctamente"
    return bmr
