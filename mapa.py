class Mapa:
    #Muestra el mapa al usuario para fines visuales

    def __init__(self):
        pass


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
        print(mapa_juego) #Lo que está en el centro de color naranja es el personaje con carita sonriente