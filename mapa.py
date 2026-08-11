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
        (   XARKATHOR    ) <==== [ <(°V°)> ] ====>   (   PANTANO    )
        | \!   ||   !/ |          /      \             ~~ (¥) ~~~~~ ~~
            \  /\  /\  /         /        \             ~ ~ ~ ~ ~ ~ ~
            \/  \/  \/          /          \
                               v            v
                    /^\  /\/\               _  _   _
                    /   \/    \            | || | | |   ~ ~ ~
                /  /  ()  \ \              | || |_| |  ~~~~~~~
                ( CUEVAS DEL  )            (   DESIERTO Del  )
                (    CAOS     )            (       CAOS      )
                \___________/              \_________________/
        """

        print(mapa_juego)

    def mapa_novato(self):
        mapa_juego = r"""
                               ,v,  /\  ,v,
                               /|||\/||\/|||\
                               (   PRADERAS   )
                                `''''''''''''`
                                     ^
                                     |
                                     |
                                     |
                                     
                                (    1    )
                                    
                                 [ <(°V°)> ] (Tú)
       
        """

        #Lo que está en el centro de color naranja es el personaje con carita sonriente

#Testeo rápido para ver el mapa visualmente

mapa_testeo = Mapa()

mapa_testeo.muestra_mapa()