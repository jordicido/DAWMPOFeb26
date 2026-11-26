from mascota import Mascota

def imprimir_bonito():
    print(f"Print bonito")

def main():
    floki = Mascota("Floki", "gato")
    print(floki)

# Esta condicion es cierta cuando ejecuto
# principal.py, otherwise es falso
if __name__ == "__main__":
    main()