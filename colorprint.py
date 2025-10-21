from colorama import Fore, Style, init

# Inicializa colorama para habilitar colores en Windows y otros entornos
init(autoreset=True)

class ColorPrint:
    """Clase de utilidades para imprimir texto con colores en consola."""

    @staticmethod
    def red(texto):
        """Imprime texto en rojo (errores, alertas)."""
        print(Fore.RED + str(texto) + Style.RESET_ALL)

    @staticmethod
    def green(texto):
        """Imprime texto en verde (éxito, menús)."""
        print(Fore.GREEN + str(texto) + Style.RESET_ALL)

    @staticmethod
    def yellow(texto):
        """Imprime texto en amarillo (información, advertencias)."""
        print(Fore.YELLOW + str(texto) + Style.RESET_ALL)

    @staticmethod
    def cyan(texto):
        """Imprime texto en cian (resultados de consultas)."""
        print(Fore.CYAN + str(texto) + Style.RESET_ALL)
