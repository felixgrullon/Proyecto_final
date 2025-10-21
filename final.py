import requests
import pandas as pd
import sqlalchemy
from sqlalchemy import create_engine
from sqlalchemy import Column, Integer, String, DateTime, Double
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import matplotlib.pyplot as plt
from models import PreciosCripto
import time
from colorama import Fore, Style, init, Back
from colorprint import ColorPrint

class ObtenerDatos:
    
    def __init__(self):
        self.api_url = 'https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=100&page=1'
        self.engine = create_engine('mysql+pymysql://python:pyth0n@rabano.sytes.net/UAPA') 
        
        
    def obtener_precios_criptomonedas_api(self):
        try:
            reponse = requests.get(self.api_url, timeout=10)
            reponse.raise_for_status()
            data = reponse.json()
            if not data:
                raise ValueError("La API no retorno datos")
            precios = []
            #contador = 0;
            for crypto in data:
                precios.append([crypto['name'], crypto['current_price']])
                #contador += 1
            
            return precios
        except (requests.RequestException, ValueError) as e:
            print(f"Error al obtener datos de la API: {e}")
            return []
    
    def crear_dataframe_api(self,precios):
        df = pd.DataFrame(precios, columns=['criptomoneda','precio'])
        return df
    
    def guardar_datos_en_db(self,df):
        df.to_sql('precios_cripto', self.engine,if_exists='append', index=False)
    
    def get_criptos_db(self):
        Session = sessionmaker(bind=self.engine)
        session = Session()
        monedas = session.query(PreciosCripto).all()
        
        criptos = []
        for moneda in monedas:
            print(moneda.id)
            print(moneda.criptomoneda)
            print(moneda.precio)
            criptos.append([moneda.id,moneda.criptomoneda[:10], moneda.precio])
        df = pd.DataFrame(criptos, columns=['id','criptomoneda','precio'])     
        return df
    
    def get_filtrar_datos(self, df):
        df_filtrado = df.loc[df['precio'] >= 1]
        df_ordenado_cripto_desc = df_filtrado.sort_values('precio', ascending=False)
        df_crypto_main = df_ordenado_cripto_desc.head(10)
        return df_crypto_main
    
    def consulta_en_db(self):
        Session = sessionmaker(bind=self.engine)
        session = Session()
        lista = session.query(PreciosCripto).order_by(PreciosCripto.fecha_de_carga.desc()).limit(15).all()
        for lst in lista:
            ColorPrint.cyan(lst)
    
class VisualizarDatos:
    
    def __init__(self, df):
        self.df = df
        
    def crear_grafico_linea(self):
        self.df.plot(kind='line',x = 'criptomoneda', y = 'precio')
        plt.show()
    
    def crear_grafico_barras(self):   
        self.df.plot(kind='bar',x = 'criptomoneda', y = 'precio')
        plt.show()
        
    
        # plt.bar(self.df['criptomoneda'], self.df['precio'])
        # plt.xlabel('cripto')
        # plt.ylabel('precio usd')
        # plt.title('Grafico de barras')
        # plt.show()
        
        



class Menu:
    
    def __init__(self):
        
        menu_opciones = {
                "1": Carga_Datos,
                "2": Ver_Grafico_Linea,
                "3": Ver_Grafico_Barras,
                "4": Consulta_en_DB,
                "0": salir
                    }

        
        
        
        while True:
            ColorPrint.green(r"""
                ███╗   ███╗███████╗███╗   ██╗██╗   ██╗
                ████╗ ████║██╔════╝████╗  ██║██║   ██║
                ██╔████╔██║█████╗  ██╔██╗ ██║██║   ██║
                ██║╚██╔╝██║██╔══╝  ██║╚██╗██║██║   ██║
                ██║ ╚═╝ ██║███████╗██║ ╚████║╚██████╔╝
                ╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝
                        === MENÚ PRINCIPAL ===
            """)


            ColorPrint.green("\n================= ELIGE LA OPCION DESEADA ===================")

            for clave, funcion in menu_opciones.items():
                if clave == "0":
                    ColorPrint.green("0. Salir" )
                else:
                    ColorPrint.green(f"{clave}. {funcion.__name__}")

            opcion = input(Fore.YELLOW + "Elige una opción: " + Style.RESET_ALL)
            accion = menu_opciones.get(opcion)
            if accion:
                accion()
            else:
                ColorPrint.red("Opción inválida.")
                time.sleep(2)



def Carga_Datos():
    gestionarDatos = ObtenerDatos()
    precios = gestionarDatos.obtener_precios_criptomonedas_api()
    df = gestionarDatos.crear_dataframe_api(precios)
    gestionarDatos.guardar_datos_en_db(df)

def Ver_Grafico_Linea():
    gestionarDatos = ObtenerDatos()
    df2 = gestionarDatos.get_criptos_db()
    df_filtrado = gestionarDatos.get_filtrar_datos(df2)
    Visualizador = VisualizarDatos(df_filtrado)
    Visualizador.crear_grafico_linea()
    
def Ver_Grafico_Barras():
    gestionarDatos = ObtenerDatos()
    df2 = gestionarDatos.get_criptos_db()
    df_filtrado = gestionarDatos.get_filtrar_datos(df2)
    Visualizador = VisualizarDatos(df_filtrado)
    Visualizador.crear_grafico_barras()
    
def Consulta_en_DB():
    gestionarDatos = ObtenerDatos() 
    gestionarDatos.consulta_en_db()   


def salir():
    #session.close()
#    game.SessionClose()
    ColorPrint.yellow("¡Hasta luego!") 
    exit()



Menu()