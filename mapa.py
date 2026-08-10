class Mapa:
    #Muestra el mapa al usuario para fines visuales
    def muestra_mapa(self):
        
        mapa_juego = r"""
                                ,v,  /\  ,v,
                                /|||\/||\/|||\
                                (   PRADERAS   )
                                `''''''''''''`
                                     ^
                                     |
            /\  /\  /\               |                 ~ ~ ~ ~ ~ ~ ~
            /  \/  \/  \             |                ~~  (¥)  ~~~ ~
        | /!   ()   !\ |             |               ~~~~~ ~~~ (¥) ~~
        (   XARKATHOR    ) <==== [ CENTRO ] ====>   (   PANTANO    )
        | \!   ||   !/ |          /      \             ~~ (¥) ~~~~~ ~~
            \  /\  /\  /         /        \             ~ ~ ~ ~ ~ ~ ~
            \/  \/  \/          /          \
                               v            v
                    /^\  /\/\                 _  _   _
                    /   \/    \               | || | | |   ~ ~ ~
                /  /  ()  \ \              | || |_| |  ~~~~~~~
                ( CUEVAS DEL  )            (   DESIERTO Del     )
                (    CAOS     )            (       CAOS      )
                \___________/              \_________________/
        """

        print(mapa_juego)

#Testeo rápido para ver el mapa visualmente

mapa_testeo = Mapa()

mapa_testeo.muestra_mapa()