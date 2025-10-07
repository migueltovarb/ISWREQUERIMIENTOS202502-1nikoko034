import csv
import os
import time

ARCHIVO = 'contactos.csv'
CAMPOS = ['Nombre', 'Teléfono', 'Correo', 'Cargo']


def inicializar_archivo():
        if not os.path.exists(ARCHIVO):
            with open(ARCHIVO, mode='w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=CAMPOS)
                writer.writeheader()

def cargar_contactos():
    with open(ARCHIVO, mode='r', newline='') as f:
        reader = csv.DictReader(f)
        return list(reader)

def guardar_contacto(contacto):
        with open(ARCHIVO, mode='a', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            writer.writerow(contacto)

def correo_existe(correo):
    contactos = cargar_contactos()
    return any(c['Correo'].lower() == correo.lower() for c in contactos)

def registrar_contacto():
    print("\n--- Registrar nuevo contacto ---")
    nombre = input("Nombre: ").strip()
    telefono = input("Teléfono: ").strip()
    correo = input("Correo electrónico: ").strip()
    cargo = input("Cargo: ").strip()

def correo_existe(correo):
    print("⚠️ Ya existe un contacto con ese correo.")
    return
contacto = {'Nombre': nombre, 'Teléfono': telefono, 'Correo': correo, 'Cargo': cargo}
guardar_contacto(contacto)
print("✅ Contacto registrado correctamente.")

def buscar_contacto():
    print("\n--- Buscar contacto ---")
    termino = input("Ingrese nombre o correo a buscar: ").strip().lower()
    contactos = cargar_contactos()
    encontrados = [c for c in contactos if termino in c['Nombre'].lower() or termino in c['Correo'].lower()]

    if encontrados:
        print("\n📋 Resultados:")
        for c in encontrados:
            print(f"- {c['Nombre']} | {c['Teléfono']} | {c['Correo']} | {c['Cargo']}")
        else:
            print("❌ No se encontró ningún contacto con ese término.")

def listar_contactos():
    print("\n--- Lista de contactos ---")
    contactos = cargar_contactos()
    if not contactos:
        print("📭 No hay contactos registrados.")
        return

        for c in contactos:
            print(f"- {c['Nombre']} | {c['Teléfono']} | {c['Correo']} | {c['Cargo']}")

def eliminar_contacto():
    print("\n--- Eliminar contacto ---")
    correo = input("Ingrese el correo del contacto a eliminar: ").strip()
    contactos = cargar_contactos()
    nuevos_contactos = [c for c in contactos if c['Correo'].lower() != correo.lower()]

    if len(contactos) == len(nuevos_contactos):
        print("❌ No se encontró un contacto con ese correo.")
    else:
        with open(ARCHIVO, mode='w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            writer.writeheader()
            writer.writerows(nuevos_contactos)
            print("🗑️ Contacto eliminado correctamente.")

def mostrar_menu():
    print("\n--- Menú de Contactos ConnectMe ---")
    print("1. Registrar nuevo contacto")
    print("2. Buscar contacto")
    print("3. Listar todos los contactos")
    print("4. Eliminar contacto")
    print("5. Salir):")