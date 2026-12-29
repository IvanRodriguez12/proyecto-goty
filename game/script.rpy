#CONFIGURACIÓN GENERAL
define config.rollback_enabled = False

#PERSONAJES
define j = Character("Joaquín")
define z = Character("???")

#ESCENARIOS
image fondo_negro = Solid("#000000")

image ciudad:
    "images/ciudad.png"
    xysize (config.screen_width, config.screen_height)
    fit "cover"
    xalign 0.5
    yalign 0.5

image facultad:
    "images/facultad.png"
    xysize (config.screen_width, config.screen_height)
    fit "cover"
    xalign 0.5
    yalign 0.5

#SPRITES
image joaquin:
    "images/juaquin.png"
    zoom 0.45


#INTRODUCCIÓN
label start:

    scene fondo_negro

    "Hay veces en que me cuesta creer la mala suerte que tengo."

    scene ciudad

    play music "audio/ambientacion_ciudad.mp3"

    "Eran las 23:15 cuando salí de la facultad para volver caminando a mi casa, que está en un pueblo fuera de la ciudad."

    "Perdí mi SUBE en el colectivo de ida (me di cuenta al salir de la facultad, cuando revisé mis bolsillos), mi celular se apagó apenas crucé una cuadra y no traje mis llaves."

    "Como era tarde y ninguno de mis compañeros vivía por esa parte, nadie quería acompañarme. Por eso terminé volviendo solo."

    # Cambiar el fondo de ciudad

    "El silencio de la noche solo era interrumpido de a ratos por algún auto o moto que pasaba más rápido de lo debido."

    "Mi mamá diría que fue una noche preciosa, con la brisa fresca y una luna tan bonita; ¿cómo no lo diría?"

    "Seguí adelante. Recordé que Joaquín me había contado algo antes de la segunda clase."

    # Transición como difuminado.
    # Joaquín tiene una expresión preocupada.

    scene facultad with dissolve

    show joaquin at center

    j "¿Viste que Isabel no andaba viniendo a la facultad?"

    "Me susurró, como si no quisiera que nadie más se enterara, aunque al final todos lo hicieron."

    j "Su hermana, María, desapareció. Todavía no la encuentran, es terrible."

    scene fondo_negro with Dissolve(2.5)

    "Me sentí muy mal cuando lo escuché y había varios que estaban inquietos por esto."

    "No era la primera: otros alumnos de la facultad habían ido desapareciendo en las últimas semanas."

    "La policía supuestamente no había podido encontrar a ninguno, ni siquiera al responsable."

    "Sea quien sea, deseé que lo encontraran pronto. Sobre todo, porque no quería ser el siguiente."

    z "¿Querés un panchito?"

    return

