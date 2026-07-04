# Pruebas iniciales y familarización con Python y Pytest

## Descripción

Este proyecto sirve para automatizar pruebas sobre la API del sitio Urban Grocers donde se comprueban valores y limites de campos 

---

## Tecnologías utilizadas

- **Python** 3.14
- **pytest** 9.0.3

---

## Instrucciones de ejecución

- Para ejecutar las pruebas relacionadas con el nombre de los kits, se puede hacer con el comando `pytest create_kit_name_kit_test.py`
- Para ejecutar las pruebas relacionadas con usuarios, se puede hacer con el comando `pytest sender_stand_request.py`

> **Nota:** En caso de querer modificar datos de usuario, estos pueden ser modificados en el archivo `data.py` siguiendo los requisitos de API.

---

## Estructura del proyecto

```
├── sender_stand_request.py       # Creacion de usuarios
├── create_kit_name_kit_test.py   # Creacion de kits
├── data.py                       # Datos de usuario configurables
└── README.md                     # Documentación del proyecto
```
