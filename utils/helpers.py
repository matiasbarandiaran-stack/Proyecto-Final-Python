# -*- coding: utf-8 -*-
"""
Created on Fri Nov 28 19:11:36 2025

@author: matia
"""

import os
from colorama import init, Fore, Style

# iniciamos colorama
init(autoreset=True)

def limpiar_pantalla():
    ''' Para cada vez que aparezca el menu, decidir si todas las acciones que tomamos anteriormente se borren o en su lugar preferimos tener el historial de todas las acciones que venimos ejecutando'''
    os.system('cls' if os.name == 'nt' else 'clear')
    
def imprimir_titulo(texto):
    print(f"\n{Fore.CYAN}{Style.BRIGHT}=== {texto.upper()} === {Style.RESET_ALL} ")
    
def imprimir_error(texto):
    print(f"{Fore.RED} Error {texto}{Style.RESET_ALL}")
    
def imprimir_exito(texto):
    print(f'{Fore.GREEN} {texto}{Style.RESET_ALL}')

def validar_input_string(prompt):
    while True:
        dato = input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}").strip() #se va a pedir que se ingrese el nombre del producto
        if dato:
            return dato
        imprimir_error('El campo no puede estar vacio')
        
def validar_input_float(prompt):
    '''se busca validar que no se ingresen valores menores a cero (negativo)'''
    while True:
        try:
            dato = float(input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}"))
            if dato >= 0:
                return dato
            imprimir_error('El numero debe ser positivo')
        except ValueError:
            imprimir_error('El campo tiene que ser un numero valido.')

def validar_input_int(prompt):
    '''se busca validar que no se ingresen valores menores a cero (negativo)'''
    while True:
        try:
            dato = int(input(f"{Fore.YELLOW}{prompt}: {Style.RESET_ALL}"))
            if dato >= 0:
                return dato
            imprimir_error('El numero debe ser positivo')
        except ValueError:
            imprimir_error('El campo tiene que ser un numero valido.')



            
        
        
    