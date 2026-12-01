# Inventario de productos

¿QUE HACE?
Al ejecutarlo sale un menú con estas opciones:

1.  Pide el nombre y el precio de un producto nuevo y lo guarda en la lista.
2.  Escribes el nombre de un producto y te dice si está y cuánto cuesta.
3.  Te pide el número del producto en la lista para cambiarle el precio.
4.  Borra el producto que elijas según su número.
5.  Saca por pantalla todos los productos guardados hasta el momento.
6.  Cierra el programa.


- Los productos se guardan dentro de una lista.
- Tiene decoradores : uno para comprobar que no metas un número cuando te pide el nombre (@solo_texto) y otro para dejar un espacio limpio antes de cada acción (@mostrar_titulo).
- Usa `try / except` para que el programa no falle si escribes letras donde va un numero.
