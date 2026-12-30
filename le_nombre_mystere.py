secret= 37
essai= 0
nombre= 0
while nombre != secret:
    nombre= int(input("Devinez le nombre secret: "))
    essai += 1
    if nombre > secret:
        print("Le nombre est plus grand")
    elif nombre < secret:
        print("Le nombre est plus petit")  
print("Félicitations ! Vous avez trouvé le nombre secret en", essai, "essais.")