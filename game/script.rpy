
#CONFIGURACIÓN GENERAL
init python:
    renpy.music.register_channel("musica2", "music", loop=True)

define config.rollback_enabled = False

#INTRODUCCIÓN 
label start:

    $ nombre_jugador = renpy.input("¿Cómo te llamás?", length=10).strip()

    if nombre_jugador == "":
        $ nombre_jugador = "Francisco"
    else:
        $ nombre_jugador = nombre_jugador.capitalize()

    scene fondo_negro

    "Hay veces en que me cuesta creer la mala suerte que tengo."

    scene ciudad

    play music "audio/ambientacion_ciudad.mp3"

    "Eran las 23:15 cuando salí de la facultad para volver caminando a mi casa, que está en un pueblo fuera de la ciudad."

    "Suelo tomar el colectivo o pedir un Uber que me acerque. Volver a pie siempre será mi última opción."

    "Pero está noche fue diferente."

    "Perdí la SUBE en el viaje de ida (me di cuenta al bajar, cuando revisé los bolsillos), el celular se me había quedado sin batería y, para colmo, me había olvidado las llaves en mi casa."

    "Ninguno de mis compañeros vive por esa zona, y tampoco hablo tanto con ellos como para pedirles que me acerquen."
    
    "Supongo que por eso es importante hacer contactos."

    # Cambiar el fondo de ciudad

    "El silencio de la noche solo era interrumpido de a ratos por algún auto o moto que pasaba más rápido de lo debido."

    "Mi mamá diría que fue una noche preciosa, con la brisa fresca y una luna tan bonita; ¿cómo no lo diría?"

    "Y mientras caminaba, recordé que Joaquín me había contado algo antes de la segunda clase."

    # Transición como difuminado.
    # Joaquín tiene una expresión preocupada.
    play musica2 "audio/misterio.mp3" fadein 2.0 loop

    scene facultad:
        matrixcolor SaturationMatrix(0.0)

    with dissolve

    show joaquin at center

    j "¿Viste que Isabel no andaba viniendo a la facultad?"

    "Me susurró, como si no quisiera que nadie más se enterara, aunque al final todos lo hicieron."

    j "Resulta que desapareció… Nadie sabe qué está pasando."

    p "¿Ella también? Ya es la tercera…"

    "Por mucho que investigaran, nunca encontraban nada. Aparte de que eran estudiantes, no había ninguna relación entre los desaparecidos."

    "Y los profesores, directivos, entre otros, no parecían darle mucha importancia. Casi parecía que querían que ignoráramos lo que estaba pasando."

    j "Capaz me retiro temprano hoy. No quiero tener ningún problema con eso…"

    p "¿Eh? ¿Me vas a dejar solo?"

    j "..."

    j "No es mi problema."

    "Tal vez debería haber sido un mejor amigo con mis compañeros…"

    stop musica2 fadeout 2.0

    scene fondo_negro with Dissolve(2.5)

    "Me sentí muy mal de ser dejado de lado por el único compañero con el que hablaba."

    "También me daba miedo lo de las desapariciones. Muchos estaban inquietos por eso."

    "Sea quien sea, deseé que lo encontraran pronto. Sobre todo, porque no quería ser el siguiente."

    z "¿Querés un panchito?"
    
    return
