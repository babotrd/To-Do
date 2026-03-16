def main():

    while True:

        print("Menu" \
        "\n 1. Añadir Tareas" \
        "\n 2. Ver estatus de las tareas" \
        "\n 3. Eliminar tareas" \
        "\n 4. Ordenar Tareas por nivel de importancia" \
        "\n 5. Salir")
    
        user_input = input("\n\n Ingrese una opción: ")

        if user_input != "1" and user_input != "2" and user_input != "3" and user_input != "4" and user_input != "5":
            print("Opción Invalida")

        elif user_input == "1":
            print("1")

        elif user_input == "2":
            print("2")

        elif user_input == "3":
            print("3")
            
        elif user_input == "4":
            print("4")
            
        elif user_input == "5":

            print("Adios!!")
            break

        else:
            print("Good Bye")
    


if __name__ == "__main__":
    main()