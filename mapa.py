class Mapa:
    '''Comentario unico: La clase mapa solo tiene como objetivo mostrarle las secciones que el jugador tiene desbloqueadas 
    a medida que este va subiendo de nivel. Es por esto que no se explicará más a detalle esta clase (:>) '''

    def __init__(self):
        pass


    def muestra_mapa(self): #Muestra el mapa al inicio del juego        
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

    def mapa_novato(self): #Muestra este mapa solo hasta que el jugador deje de ser nivel 4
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
                                            
                                 [ <(°V°)> ] 
        """
        print(mapa_juego) #Lo que está en el centro de color naranja es el personaje con carita sonriente

    def mapa_medio(self): #Muestra el mapa cuando el jugador está entre el nivel 5 y 8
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
                                                                 _  _   _
                            [ <(°V°)> ]   (    2    )           | || | | |  ~ ~ ~
                                                                | || |_| | ~~~~~~~ 
                                                                ( DESIERTO DEL CAOS)
                                                                \____________________/
                        """
        print(mapa_juego)
        
    def mapa_dificil(self): #Muestra el mapa cuando el jugador está entre el nivel 9 y 12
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
                                                                              _  _   _
                                    [ <(°V°)> ]   (    2    )   ====>        | || | | |  ~ ~ ~
                                                                             | || |_| | ~~~~~~~ 
                                  (     3     )                               
                                        |                                    ( DESIERTO DEL CAOS)
                                        |                                    \____________________/
                                        |
                                        |
                                   
                                    ~ ~ ~ ~ ~ ~ ~
                                   ~~  (¥)  ~~~ ~
                                  ~~~~~ ~~~ (¥) ~~
                                  (   PANTANO    )
                                   ~~ (¥) ~~~~~ ~~
                                    ~ ~ ~ ~ ~ ~ ~
    
                                """

        print(mapa_juego)
    def mapa_experto(self): #Muestra el mapa cuando el juegador está entre el nivel 13 y 16
        mapa_juego = r"""
                                    ,v,  /\  ,v,
                                    /|||\/||\/|||\
                                   (   PRADERAS   )
                                    `''''''''''''`
                                          ^
                                          |
                                          |
                                          |
                                       (  1  )  

       /^\    /\/\                                                    _  _   _
      /   \  /    \    <==== (  4  )  [ <(°V°)> ]  (  2  ) ====>     | || | | |  ~ ~ ~
    /  /   ()   \  \                                                 | || |_| | ~~~~~~~
   (   CUEVAS DEL   )                  (  3  )                         ( DESIERTO DEL CAOS)
   (      CAOS      )                     |                         \__________________/
   \________________/                     |
                                          |
                                          v

                                    ~ ~ ~ ~ ~ ~ ~
                                   ~~  (¥)  ~~~ ~
                                  ~~~~~ ~~~ (¥) ~~
                                  (   PANTANO    )
                                   ~~ (¥) ~~~~~ ~~
                                    ~ ~ ~ ~ ~ ~ ~
        """
        print (mapa_juego)

def mapa_insano(self): #Muestra el mapa cuando el jugador está entre el nivel 17 y 20
        
        mapa_juego = r"""
                                   ,v,  /\  ,v,
                                  /|||\/||\/|||\
                                  (  PRADERAS  )
                                  `''''''''''''`
                                        ^
                                        |
                                      ( 1 )
                                        |
                                        |
            /\  /\  /\                  |                  ~ ~ ~ ~ ~ ~ ~
           /  \/  \/  \                 |                 ~~  (¥)  ~~~ ~
        | /!   ()   !\ |                |                ~~~~~ ~~~ (¥) ~~
        (  XARKATHOR   ) <== ( 5 )== [<(°V°)>] === ( 3 ) ==> (  PANTANO   )
        | \!   ||   !/ |              /   \              ~~ (¥) ~~~~~ ~~
           \  /\  /\  /              /     \              ~ ~ ~ ~ ~ ~ ~
            \/  \/  \/              /       \
                                   /         \
                                 ( 4 )     ( 2 )
                                 /             \
                                v               v
                     /^\  /\/\                   _  _   _
                    /   \/    \                 | || | | |   ~ ~ ~
                 /  /   ()  \  \                | || |_| |  ~~~~~~~
                (  CUEVAS DEL   )              (  DESIERTO DEL   )
                (     CAOS      )              (      CAOS       )
                \_______________/              \_________________/
        """
        print(mapa_juego)