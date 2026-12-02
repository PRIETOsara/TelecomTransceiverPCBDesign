# Diseño PCB
## Consejos generales
Puedes seleccionar un bloque en el esquemático y se queda seleccionado también en la PCB. Ahí pulsas P (Empaquetar y mover huellas) para moverlo todo junto.

## Esquemático

### Añadir librerías (componentes) que no vienen en KiCad

1. Busca el símbolo por internet. Tiene que ser un archivo .kicad_sym.
2. Cópialo en la carpeta del proyecto, junto al archivo .kicad_pro.
3. Ve a Preferencias → Gestionar bibliotecas de símbolos → Bibliotecas específicas del proyecto, pulsa el icono de carpeta y selecciona el archivo nuevo.

### Crear áreas por bloque (clases de componente)
Sirven para que la PCB sepa qué componentes forman cada bloque (TX1, RX2…). Son necesarias para Repetir diseño.

1. Añadir → Área de reglas: haz clic en las esquinas del rectángulo que envuelve el bloque y doble clic para cerrarlo.
1. Añadir → Etiqueta directiva: colócala de forma que su punta toque el borde del área.
3. Edita la etiqueta (E) y pon el nombre del bloque en el campo Component Class.
  Importante!! poner en Component Class, no en Clase de red. Si lo pones en Clase de red, KiCad da el error «no se ha definido la clase de red».

## PCB

### Líneas rojas que envuelven cada bloque (áreas de reglas)

Después de actualizar la PCB desde el esquemático (F8), ve a Multicanal → Generar áreas de reglas. Se crea un área (línea roja) por cada bloque.

### Repetir el diseño de un bloque en los demás

1. Coloca y rutea un bloque completo (por ejemplo, TX1).
2. Selecciona la línea roja que envuelve ese bloque.
3. Ve a Herramientas → Multicanal → Repetir diseño. Se abre una ventana donde eliges a qué bloques copiarlo.
  A veces cuesta seleccionar la línea roja. Sabrás que está seleccionada cuando aparezcan los puntos blancos para editarla. Si no lo consigues, usa Alt+clic y elígela de la lista.

### Agrupar un bloque

Selecciona todo el bloque y pulsa Ctrl+G. Así se mueve entero. Para editar un componente de dentro, haz doble clic en el grupo y sal con Esc.

