
from panda3d.core import (CardMaker,  LineSegs, NodePath, TextNode,
                          TransparencyAttrib)




class Teclado:
    def __init__(self, app):
        
        self.y_teclado = -0.65
        
        #SI SE AGREGA COLOR DESDE EL CARDMAKER LUEGO NO SE PODRA CAMBIAR
        self.cm = CardMaker("rectangle")
        self.cm.setFrame(-1, 1, self.y_teclado, -1)  # Tamaño del rectángulo
        
        self.nodo_teclado = app.render2d.attachNewNode(self.cm.generate())
        
        self.nodo_teclado.setColor(0,0,0,1)
        self.nodo_teclado.setBin("background",  1)
        self.app = app
        
        
        self.cantidad_teclas = 88
        self.cantidad_blancas = 52
        self.ancho_blancas = 2 / (self.cantidad_blancas ) 
        self.cantidad_negras = 36
        self.ANCHO_BLANCA = self.ancho_blancas * 0.9
        self.ANCHO_NEGRA = self.ancho_blancas * 0.5
        self.OFFSET_NEGRA = self.ancho_blancas * 0.75
        self.posicion_inicial_teclas = 1

        #CAMBIAR A BOUNDS O DIMENSIONES DE TECLAS; ESTO CALCULA LA ALTURA
        self.ALTURA_NEGRAS = self.y_teclado + (-1 - self.y_teclado) * 0.65

        self.teclas = {
            "A0": 1, "A#0": 0, "B0": 1,
            "C1": 1, "C#1": 0, "D1": 1, "D#1": 0, "E1": 1, "F1": 1, "F#1": 0, "G1": 1, "G#1": 0, "A1": 1, "A#1": 0, "B1": 1,
            "C2": 1, "C#2": 0, "D2": 1, "D#2": 0, "E2": 1, "F2": 1, "F#2": 0, "G2": 1, "G#2": 0, "A2": 1, "A#2": 0, "B2": 1,
            "C3": 1, "C#3": 0, "D3": 1, "D#3": 0, "E3": 1, "F3": 1, "F#3": 0, "G3": 1, "G#3": 0, "A3": 1, "A#3": 0, "B3": 1,
            "C4": 1, "C#4": 0, "D4": 1, "D#4": 0, "E4": 1, "F4": 1, "F#4": 0, "G4": 1, "G#4": 0, "A4": 1, "A#4": 0, "B4": 1,
            "C5": 1, "C#5": 0, "D5": 1, "D#5": 0, "E5": 1, "F5": 1, "F#5": 0, "G5": 1, "G#5": 0, "A5": 1, "A#5": 0, "B5": 1,
            "C6": 1, "C#6": 0, "D6": 1, "D#6": 0, "E6": 1, "F6": 1, "F#6": 0, "G6": 1, "G#6": 0, "A6": 1, "A#6": 0, "B6": 1,
            "C7": 1, "C#7": 0, "D7": 1, "D#7": 0, "E7": 1, "F7": 1, "F#7": 0, "G7": 1, "G#7": 0, "A7": 1, "A#7": 0, "B7": 1,
            "C8": 1

        }

        self.crear_teclas()
        self.dibujar_texto_teclas()
        self.dibujar_separacion_octavas()
    
    #CAMBIAR A ALGO MAS SOFISTICADO, Y CONFIGURABLE
    #LA ALTURA DE LAS TECLAS VARIA DEPENDIENDO DEL TAMAÑO DE LA PANTALLA
    def crear_teclas(self):

        #C2
        indice_tecla = 0
        IZQUIERDA_PANTALLA = -1
        


        for tecla in self.teclas.keys():
            tipo = self.teclas[tecla]
             
            altura_tecla = -1 if tipo == 1 else self.ALTURA_NEGRAS
            ancho_tecla =  self.ANCHO_BLANCA if tipo == 1 else self.ANCHO_NEGRA

            pos_x = IZQUIERDA_PANTALLA + (self.ancho_blancas * (indice_tecla - (not tipo)))
            offset = self.OFFSET_NEGRA if tipo == 0 else 0

            cm = CardMaker("rectangle")
            
            cm.setFrame(0,ancho_tecla,altura_tecla ,self.y_teclado)  # Tamaño del rectángulo
            #SI SE FIJA EL COLOR AHORA, DESPUES NO SE PUEDE CAMBIAR
            
            rect = NodePath(cm.generate())
            rect.setBin("background",  3 - tipo)
            rect.setPos(pos_x + offset,0,0)
            rect.reparentTo(self.app.render2d)  # Usar render2d para escena 2D
            rect.setColor(tipo, tipo, tipo,1)
            self.teclas[tecla] = rect                       
            indice_tecla += tipo
    
    
    
    #VER SI DEJAR EL TECLADO EN RENDER O ASPECT 
    def dibujar_texto_teclas(self, n = 0):

        
        Nodo_blancas = NodePath("letras_teclas_blancas")
        Nodo_C_blancas = NodePath("letras_teclas_c_blancas")
        idx = 0 
        for nota in self.teclas.keys():
            #CAMBIAR A NO SUMAR IDX
            if "#" in nota:
                continue

            text_node = TextNode(f"text_{nota}")
            text_node.setText(nota)  # Mostrar la nota musical en el rectángulo
            text_node.setAlign(TextNode.ACenter)  # Centrar el texto
            text_node.setTextColor(0,0,0, 1)


            text_np = Nodo_C_blancas.attachNewNode(text_node) if "C" in nota else Nodo_blancas.attachNewNode(text_node)  # Adjuntar al nodo rect
            x_pos = -1 + (self.ancho_blancas * idx) + self.ancho_blancas / 2
            text_np.setPos(x_pos,0,-0.95)
            #TALVEZ USAR EL ASPECT RATIO ACA 
            text_np.setScale(0.02,0.02, 0.035)
            
            idx += 1
        Nodo_blancas.reparentTo(self.app.render2d)
        Nodo_C_blancas.reparentTo(self.app.render2d)
        Nodo_blancas.hide()
    
    def alternar_texto_teclas(self):
        pass

    #AGREGAR OPCION DE ESCOGER DONDE VA LA LINEA,
    #ESTO NO ES TECLADO NI JUEGO; TALVEZ UTIL
    def dibujar_separacion_octavas(self, letra_comienzo = "C"):
        k = [ "A","B","C","D","E","F","G"]
        indice = k.index(letra_comienzo)

        for i in range(indice, self.cantidad_blancas, 7):
            lines = LineSegs()
            lines.set_thickness(0.5)  # Grosor de la línea
            lines.set_color(0.5, 0.5, 0.5, 0.8)  # Gris semi-transparente (RGBA)
            pos_x =  -1 + self.ancho_blancas * i

            # Coordenadas en render2d (de -1 a 1)
            lines.move_to(pos_x, 0, self.y_teclado)  # punto inicial (x, y, z)
            lines.draw_to(pos_x, 0, 1)  # punto final

            # Crear nodo y colocarlo en render2d
            node = lines.create()
            line_node = NodePath(node)
            line_node.set_transparency(TransparencyAttrib.M_alpha)  # Activar transparencia
            line_node.reparent_to(self.app.render2d)  # render2d = espacio 2D
